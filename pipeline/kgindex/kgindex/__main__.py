"""kgindex CLI. Run from pipeline/kgindex with `uv run python -m kgindex <command>`."""
import argparse
import json
import sys
import time


def main():
    ap = argparse.ArgumentParser(prog="kgindex")
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("sync"); p.add_argument("--model"); p.add_argument("--full", action="store_true"); p.add_argument("--no-graph", action="store_true")
    p = sp.add_parser("recall"); p.add_argument("query"); p.add_argument("--model"); p.add_argument("--k", type=int, default=8); p.add_argument("--no-graph", action="store_true")
    p.add_argument("--kind", choices=["evergreen", "source-note", "all"], default="all")
    p = sp.add_parser("dupcheck"); p.add_argument("--title", required=True); p.add_argument("--body-file"); p.add_argument("--model")
    p = sp.add_parser("shadow"); p.add_argument("stem"); p.add_argument("--model"); p.add_argument("--no-sync", action="store_true")
    p = sp.add_parser("graph-build")
    p = sp.add_parser("graph-query"); p.add_argument("query")
    p = sp.add_parser("label-pairs"); p.add_argument("--out", required=True)
    p = sp.add_parser("eval"); p.add_argument("--model", required=True); p.add_argument("--labels", required=True); p.add_argument("--limit", type=int)
    p = sp.add_parser("lint"); p.add_argument("--dry-run", action="store_true", default=False); p.add_argument("--apply", action="store_true"); p.add_argument("--budget-min", type=float, default=18)
    p.add_argument("--recent-hours", type=float, default=24); p.add_argument("--sweep", type=int, default=40); p.add_argument("--k", type=int, default=6)
    p.add_argument("--max-judgments", type=int, default=90); p.add_argument("--out-dir"); p.add_argument("--model")
    a = ap.parse_args()
    # Libraries (ColBERT loader, LanceDB) print progress to stdout; keep stdout for the JSON result.
    import contextlib
    real_stdout = sys.stdout
    with contextlib.redirect_stdout(sys.stderr):
        out = run(a)
    if out is not None:
        real_stdout.write(out if isinstance(out, str) else json.dumps(out, indent=1, ensure_ascii=False))
        real_stdout.write("\n")


def run(a):

    if a.cmd == "sync":
        from .store import Store
        from . import graph as G
        out = {"lancedb": Store(a.model).sync(full=a.full)}
        if not a.no_graph:
            out["graph"] = G.build() if a.full else G.sync()
        return out
    elif a.cmd == "recall":
        from .retrieve import recall
        kinds = ("evergreen", "source-note") if a.kind == "all" else (a.kind,)
        from .store import Store
        t = time.time()
        res = recall(a.query, k=a.k, store=Store(a.model), kinds=kinds, use_graph=not a.no_graph)
        return {"query": a.query, "results": res, "seconds": round(time.time() - t, 2)}
    elif a.cmd == "dupcheck":
        from .retrieve import dupcheck
        from .store import Store
        body = open(a.body_file).read() if a.body_file else ""
        return dupcheck(a.title, body, store=Store(a.model))
    elif a.cmd == "shadow":
        from .retrieve import shadow
        from .store import Store
        from . import graph as G
        t = time.time()
        st = Store(a.model)
        if not a.no_sync:
            st.sync()
            G.sync()
        out = shadow(a.stem, store=st)
        out["seconds"] = round(time.time() - t, 1)
        return out
    elif a.cmd == "graph-build":
        from . import graph as G
        return G.build()
    elif a.cmd == "graph-query":
        from . import graph as G
        con = G.connect()
        try:
            return "\n".join(str(r) for r in G.query(con, a.query))
        finally:
            G.close(con)
    elif a.cmd == "label-pairs":
        from .label import label_pairs
        rows = label_pairs(a.out)
        from collections import Counter
        return Counter(r["label"] for r in rows)
    elif a.cmd == "eval":
        from .evaluate import link_recall, dup_pairs
        from .corpus import load_notes
        from .store import Store
        st = Store(a.model)
        st.sync()
        notes = load_notes()
        out = {"model": a.model, "dup_pairs": dup_pairs(st, notes, a.labels), "link_recall": link_recall(st, notes, limit=a.limit)}
        return out
    elif a.cmd == "lint":
        from .lint import run_lint
        # Default remains dry-run. --apply writes quote-checked marks and links. --dry-run wins if both are passed.
        dry = (not a.apply) or a.dry_run
        return run_lint(dry_run=dry, budget_min=a.budget_min, recent_hours=a.recent_hours, sweep=a.sweep,
                        k=a.k, max_judgments=a.max_judgments, out_dir=a.out_dir, model=a.model)


if __name__ == "__main__":
    sys.exit(main())
