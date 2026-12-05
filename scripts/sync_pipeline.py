#!/usr/bin/env python3
"""Copy the allowlisted pipeline files from the wiki repo into ./pipeline, sanitized and scanned.

The publish step runs this every hour, after sync_content.py. It never publishes anything that is not listed in
scripts/pipeline_allowlist.txt. It stages the copy in .pipeline-staging, sanitizes it, scans it, and only then replaces
./pipeline. When the scan fails it leaves ./pipeline as it was and exits with code 3, and the publish step still
publishes the notes.

Usage: python3 scripts/sync_pipeline.py [--wiki PATH] [--out DIR]   (--out stages into DIR for a preview)
Exit codes: 0 copied, 2 allowlist problem, 3 scan failed.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
ALLOWLIST = REPO / "scripts" / "pipeline_allowlist.txt"
STATIC = REPO / "scripts" / "pipeline_static"
STATIC_MAP = {"README.md": "README.md", "opencode.provider.example.json": "opencode.provider.example.json"}
MAX_BYTES = 1_000_000
BLOCKED_PARTS = {".cache", ".env", ".venv", ".kg-tmp", "archive", "knowledge-graph", "raw", "source-notes", "evergreen",
                 "MOCs", "webapp", "__pycache__", ".git"}
BLOCKED_SUFFIX = (".log", ".bak", ".db", ".lance", ".sqlite", ".pem", ".key", ".pyc", ".env")

# Text replacements applied to every copied file, in order.
HOME = "/home/gb10/"
EMAIL = re.compile(r"([A-Za-z0-9._-]+)@(?:localhost|users\.noreply\.github\.com)")
PY_HOME = re.compile(r"([\"'])" + re.escape(HOME) + r"([^\"'\n]*)\1")

# Anything that matches one of these after sanitizing blocks the copy.
DENY = [
    (re.compile(r"/home/|/Users/|/root/"), "absolute home path"),
    (re.compile(r"\bgb10\b"), "host or user name"),
    (re.compile(r"GB10_SUDO|\bsudo\b", re.I), "sudo reference"),
    (re.compile(r"\bssh\b", re.I), "ssh reference"),
    (re.compile(r"passw(?:or)?d", re.I), "password reference"),
    (re.compile(r"tailscale|\.ts\.net", re.I), "tailnet reference"),
    (re.compile(r"\b(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01])|169\.254|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7]))\.\d{1,3}\.\d{1,3}\b"),
     "private IP address"),
    (re.compile(r"\b127\.0\.0\.1\b"), "loopback IP (use localhost)"),
    (re.compile(r"(?<![\w.-])[\w.+-]+@(?!example\.invalid)[\w-]+\.[\w.-]+"), "email address"),
    (re.compile(r"(?i)(api[_-]?key|secret|token|passw\w*)\s*[:=]\s*[\"'][A-Za-z0-9_\-+/=]{12,}[\"']"), "credential assignment"),
    (re.compile(r"(?i)bearer\s+[A-Za-z0-9_\-.=]{16,}"), "bearer token"),
    (re.compile(r"(?<![A-Za-z0-9_-])(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|sk-[A-Za-z0-9_-]{32,}|AKIA[0-9A-Z]{16}"
                r"|xox[baprs]-[A-Za-z0-9-]{10,}|hf_[A-Za-z0-9]{30,}|AIza[0-9A-Za-z_-]{35})"), "key-like string"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key"),
]


def log(msg):
    print(f"[pipeline] {msg}", flush=True)


def parse_allowlist():
    entries = []
    for n, line in enumerate(ALLOWLIST.read_text().splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        src, _, dst = (p.strip() for p in line.partition("=>"))
        dst = dst or (src[len("pipeline/"):] if src.startswith("pipeline/") else src)
        for p in (src, dst):
            parts = Path(p).parts
            if p.startswith("/") or ".." in parts or "*" in p or "?" in p:
                raise ValueError(f"allowlist line {n}: absolute, parent or glob path: {p}")
            if set(parts) & BLOCKED_PARTS or p.endswith(BLOCKED_SUFFIX):
                raise ValueError(f"allowlist line {n}: blocked path: {p}")
        entries.append((src, dst))
    dups = {d for _, d in entries if [x for _, x in entries].count(d) > 1}
    if dups:
        raise ValueError(f"duplicate destinations: {sorted(dups)}")
    return entries


def sanitize(src, text):
    if src.endswith(".py"):
        text = PY_HOME.sub(lambda m: f'os.path.expanduser("~/{m.group(2)}")', text)
    if src.endswith(".service"):
        text = re.sub(r"^User=.*\n", "", text, flags=re.M)
        text = text.replace(HOME, "%h/")
    elif src.endswith(".sh"):
        text = text.replace(HOME, "$HOME/")
    text = text.replace(HOME, "~/")
    text = text.replace("127.0.0.1", "localhost")
    text = EMAIL.sub(r"\1@example.invalid", text)
    text = text.replace("the GB10 CPU", "the host CPU")
    return text


def scan(stage):
    hits = []
    for p in sorted(stage.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(stage)
        if p.stat().st_size > MAX_BYTES:
            hits.append(f"{rel}: larger than {MAX_BYTES} bytes")
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            hits.append(f"{rel}: not UTF-8 text")
            continue
        if rel.name == "uv.lock":
            text = re.sub(r"https://[^\s\"']+", "", text)  # registry URLs and hashes are not secrets
            text = re.sub(r"(?:sha256|hash)\s*=\s*\"[0-9a-f]{64}\"", "", text)
        for pat, why in DENY:
            m = pat.search(text)
            if m:
                line = text[:m.start()].count("\n") + 1
                hits.append(f"{rel}:{line}: {why}")
        if rel.suffix == ".py":
            try:
                compile(p.read_text(encoding="utf-8"), str(rel), "exec")
            except SyntaxError as e:
                hits.append(f"{rel}: sanitized file does not compile ({e.msg}, line {e.lineno})")
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--wiki", type=Path, default=Path.home() / "autolearn-knowledge-graph")
    ap.add_argument("--out", type=Path, help="stage into this folder instead of ./pipeline (preview)")
    args = ap.parse_args()
    try:
        entries = parse_allowlist()
    except ValueError as e:
        log(f"allowlist error: {e}")
        return 2
    tracked = set(subprocess.run(["git", "-C", str(args.wiki), "ls-files"], capture_output=True, text=True).stdout.splitlines())
    stage = REPO / ".pipeline-staging"
    shutil.rmtree(stage, ignore_errors=True)
    stage.mkdir()
    missing = []
    for src, dst in entries:
        if src not in tracked or not (args.wiki / src).is_file():
            missing.append(src)
            continue
        out = stage / dst
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(sanitize(src, (args.wiki / src).read_text(encoding="utf-8")), encoding="utf-8")
    if missing:
        log(f"allowlisted files missing or untracked in the wiki repo, not copying: {missing}")
        shutil.rmtree(stage)
        return 2
    for name, dst in STATIC_MAP.items():
        shutil.copy2(STATIC / name, stage / dst)
    hits = scan(stage)
    if hits:
        log("scan failed, pipeline copy skipped (notes still publish):\n  " + "\n  ".join(hits))
        shutil.rmtree(stage)
        return 3
    dest = args.out or (REPO / "pipeline")
    shutil.rmtree(dest, ignore_errors=True)
    stage.rename(dest)
    log(f"copied {len(entries)} allowlisted files into {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
