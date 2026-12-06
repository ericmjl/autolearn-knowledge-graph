#!/usr/bin/env python3
"""Public-content gate for this repo.

Everything committed here is public (github.com/ericmjl/autolearn-knowledge-graph), and the hourly job commits with
`git add -A`. This check runs as the pre-commit hook, the pre-push hook (both in .githooks/) and in CI. It blocks:

  1. paths that must stay on the machine that runs the loop (environments, logs, run state, keys, archive/, webapp/)
  2. files over 1 MB (a few known data files may grow to 10 MB)
  3. key-like strings (GitHub, OpenAI-style, AWS, Slack, Hugging Face, Google keys, private keys) in any text file
  4. in code, config and docs only: home paths, the host user name, sudo/ssh/password mentions, tailnet names,
     private or loopback IPs, email addresses, credential assignments and bearer tokens

Findings print as `path[:line]: reason`, never the matched text.

Usage:
  check_public.py --staged            files in the index (pre-commit)
  check_public.py --commits SHA...    every file each commit adds or changes (pre-push)
  check_public.py --tree              every tracked file in the working tree (CI, manual)
Exit code 0 = clean, 1 = findings, 2 = usage or git error.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import PurePosixPath

MAX_BYTES = 1_000_000
BIG_OK = {  # data files that may exceed MAX_BYTES, up to BIG_MAX
    "knowledge-graph/data/graph.json", "knowledge-graph/data/link-proposals.jsonl",
    "knowledge-graph/data/lint-log.jsonl", "knowledge-graph/data/lint-proposals.jsonl",
    "knowledge-graph/entities/definitions.json", "knowledge-graph/entities/mentions.json",
    "knowledge-graph/entities/aliases.json", "knowledge-graph/entities/state.json",
    "uv.lock", "pipeline/kgindex/uv.lock", "site/credits.json",
}
BIG_MAX = 10_000_000

BLOCKED_PARTS = {".env", ".venv", ".kg-tmp", "__pycache__", "node_modules", ".quartz-src", ".pytest_cache", ".git"}
BLOCKED_TOP = {"archive", "webapp", "content", "public"}
BLOCKED_SUFFIX = (".pem", ".key", ".pyc", ".db", ".sqlite", ".duckdb", ".lance", ".lbdb", ".log", ".bak")
BLOCKED_EXACT = {"questions.jsonl", "knowledge-graph/data/run-log.jsonl", "knowledge-graph/entities/sample.json"}
BLOCKED_PREFIX = ("knowledge-graph/entities/phase1/", "knowledge-graph/entities/history/")
BLOCKED_NAME = re.compile(r"(^|/)(\.env(\..*)?|id_[a-z0-9]+|.*_SPOTCHECK\.md)$")

SECRET_PATTERNS = [
    (re.compile(r"(?<![A-Za-z0-9_-])gh[pousr]_[A-Za-z0-9]{30,}"), "GitHub token"),
    (re.compile(r"(?<![A-Za-z0-9_-])github_pat_[A-Za-z0-9_]{40,}"), "GitHub token"),
    (re.compile(r"(?<![A-Za-z0-9_-])sk-[A-Za-z0-9_-]{32,}"), "API key (sk-)"),
    (re.compile(r"(?<![A-Za-z0-9_-])AKIA[0-9A-Z]{16}"), "AWS access key"),
    (re.compile(r"(?<![A-Za-z0-9_-])xox[baprs]-[A-Za-z0-9-]{10,}"), "Slack token"),
    (re.compile(r"(?<![A-Za-z0-9_-])hf_[A-Za-z0-9]{30,}"), "Hugging Face token"),
    (re.compile(r"(?<![A-Za-z0-9_-])AIza[0-9A-Za-z_-]{35}"), "Google API key"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key"),
    (re.compile(r"(?i)(aws[^\n]{0,30}?secret[^\n]{0,20}?)([A-Za-z0-9/+]{40})(?![A-Za-z0-9/+])"), "AWS secret key"),
]
DENY = [
    (re.compile(r"/home/|/Users/|/root/"), "absolute home path"),
    (re.compile(r"\bgb10\b"), "host user name"),
    (re.compile(r"GB10_SUDO|\bsudo\b", re.I), "sudo reference"),
    (re.compile(r"\bssh\b", re.I), "ssh reference"),
    (re.compile(r"passw(?:or)?d", re.I), "password reference"),
    (re.compile(r"tailscale|\.ts\.net", re.I), "tailnet reference"),
    (re.compile(r"\b(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01])|169\.254|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7]))"
                r"\.\d{1,3}\.\d{1,3}\b"), "private IP address"),
    (re.compile(r"\b127\.0\.0\.1\b|\b0\.0\.0\.0\b"), "loopback or wildcard IP (use localhost)"),
    (re.compile(r"(?<![\w.-])[\w.+-]+@(?!example\.invalid\b|users\.noreply\.github\.com\b)[\w-]+\.[\w.-]+"),
     "email address"),
    (re.compile(r"(?i)(api[_-]?key|secret|token|passw\w*)\s*[:=]\s*[\"'][A-Za-z0-9_\-+/=]{12,}[\"']"),
     "credential assignment"),
    (re.compile(r"(?i)bearer\s+[A-Za-z0-9_\-.=]{16,}"), "bearer token"),
]
# Notes and entity data talk about ssh, passwords and IPs as topics, so they only get the key-pattern scan.
CONTENT_PREFIX = ("raw/", "source-notes/", "evergreen/", "MOCs/", "knowledge-graph/", "Index.md", "site/credits.json")
DENY_EXEMPT = {"scripts/check_public.py"}  # it holds the patterns itself
ZERO = "0" * 40


def git(*args: str, binary: bool = False):
    r = subprocess.run(["git", *args], capture_output=True)
    if r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.decode(errors='replace').strip()}")
    return r.stdout if binary else r.stdout.decode()


def path_problem(path: str) -> str | None:
    parts = PurePosixPath(path).parts
    if set(parts) & BLOCKED_PARTS:
        return "local-only folder"
    if parts and parts[0] in BLOCKED_TOP:
        return f"local-only top-level folder {parts[0]}/"
    if path in BLOCKED_EXACT or path.startswith(BLOCKED_PREFIX):
        return "local run state or prototype file"
    if path.endswith(BLOCKED_SUFFIX) or BLOCKED_NAME.search(path):
        return "blocked file type (keys, logs, databases, backups, env files)"
    return None


def content_problems(path: str, data: bytes) -> list[str]:
    hits = []
    limit = BIG_MAX if path in BIG_OK else MAX_BYTES
    if len(data) > limit:
        return [f"{path}: {len(data):,} bytes, over the {limit:,}-byte limit"]
    if b"\0" in data[:8000]:
        return [f"{path}: binary file"]
    text = data.decode("utf-8", errors="replace")
    for pat, why in SECRET_PATTERNS:
        for m in pat.finditer(text):
            hits.append(f"{path}:{text.count(chr(10), 0, m.start()) + 1}: {why}")
    if path.startswith(CONTENT_PREFIX) or path in DENY_EXEMPT:
        return hits
    scan = text
    if PurePosixPath(path).name == "uv.lock":  # registry URLs and hashes are not secrets
        scan = re.sub(r"https://[^\s\"']+", "", scan)
        scan = re.sub(r"(?:sha256|hash)\s*=\s*\"[0-9a-f]{64}\"", "", scan)
    for pat, why in DENY:
        for m in pat.finditer(scan):
            hits.append(f"{path}:{scan.count(chr(10), 0, m.start()) + 1}: {why}")
    return hits


def check(items) -> list[str]:
    """items: iterable of (label, path, bytes-or-None). None means the path is being deleted."""
    found = []
    for label, path, data in items:
        if data is None:
            continue
        why = path_problem(path)
        if why:
            found.append(f"{label}{path}: {why}")
            continue
        found += [label + h for h in content_problems(path, data)]
    return found


def staged_items():
    out = git("diff", "--cached", "--name-only", "-z", "--no-renames", "--diff-filter=ACMRT").split("\0")
    for path in filter(None, out):
        yield "", path, git("show", f":{path}", binary=True)


def commit_items(shas):
    for sha in shas:
        out = git("diff-tree", "-r", "--root", "--no-commit-id", "--name-only", "-z", "--no-renames",
                  "--diff-filter=ACMRT", sha).split("\0")
        for path in filter(None, out):
            yield f"{sha[:8]} ", path, git("show", f"{sha}:{path}", binary=True)


def tree_items():
    from pathlib import Path
    for path in filter(None, git("ls-files", "-z").split("\0")):
        p = Path(path)
        if p.is_symlink():
            yield "", path, str(p.readlink()).encode()
        elif p.is_file():
            yield "", path, p.read_bytes()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--staged", action="store_true")
    g.add_argument("--commits", nargs="+", metavar="SHA")
    g.add_argument("--tree", action="store_true")
    a = ap.parse_args()
    try:
        items = staged_items() if a.staged else commit_items(a.commits) if a.commits else tree_items()
        found = check(items)
    except RuntimeError as e:
        print(f"[check_public] {e}", file=sys.stderr)
        return 2
    if found:
        print(f"[check_public] BLOCKED: {len(found)} finding(s). This repo is public; fix these first:", file=sys.stderr)
        for f in found[:200]:
            print(f"  {f}", file=sys.stderr)
        if len(found) > 200:
            print(f"  ... and {len(found) - 200} more", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
