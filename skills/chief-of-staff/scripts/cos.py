#!/usr/bin/env python3
"""State keeper for the chief-of-staff skill: queue, run ledger, WIP limits, flow report."""
import argparse
import json
import os
import statistics
import sys
import time
from pathlib import Path

DIR = Path(os.environ.get("COS_DIR", ".cos"))
DEFAULT_CONFIG = {
    "stages": ["inbox", "active", "blocked", "waiting-principal", "done"],
    "wip_limits": {"active": 3, "waiting-principal": 5},
}
AUTHORITY = """# Authority register

The principal edits this file. The chief of staff reads it before escalating or acting.

## May decide without asking

## Must ask first
- Anything irreversible, anything that spends money, anything sent to people outside the team.
- Changes to this file, to WIP limits, and to goals.
"""


def now():
    return int(time.time())


def load(name):
    p = DIR / name
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()] if p.exists() else []


def append(name, rec):
    with (DIR / name).open("a") as f:
        f.write(json.dumps(rec) + "\n")


def config():
    p = DIR / "config.json"
    if not p.exists():
        sys.exit(f"No {DIR}/ here. Run: cos.py init")
    return json.loads(p.read_text())


def items():
    out = {}
    for e in load("queue.jsonl"):
        it = out.setdefault(e["id"], {"id": e["id"], "title": "", "history": []})
        if e.get("title"):
            it["title"] = e["title"]
        it["stage"] = e["stage"]
        it["history"].append((e["stage"], e["ts"], e.get("note", "")))
    return out


def age(seconds):
    if seconds < 3600:
        return f"{seconds // 60}m"
    if seconds < 172800:
        return f"{seconds / 3600:.1f}h"
    return f"{seconds / 86400:.1f}d"


def check_limit(cfg, its, stage):
    limit = cfg["wip_limits"].get(stage)
    count = sum(1 for i in its.values() if i["stage"] == stage)
    if limit is not None and count >= limit:
        sys.exit(
            f"REFUSED: '{stage}' holds {count} items and its limit is {limit}. "
            f"Finish or move one first. Only the principal changes limits ({DIR}/config.json)."
        )


def cmd_init(a):
    DIR.mkdir(exist_ok=True)
    for name, body in (
        ("config.json", json.dumps(DEFAULT_CONFIG, indent=2) + "\n"),
        ("authority.md", AUTHORITY),
        ("decisions.md", "# Decision log\n"),
    ):
        if not (DIR / name).exists():
            (DIR / name).write_text(body)
    print(f"Initialised {DIR}/")


def cmd_add(a):
    cfg, its = config(), items()
    if a.stage not in cfg["stages"]:
        sys.exit(f"Unknown stage '{a.stage}'. Stages: {', '.join(cfg['stages'])}")
    check_limit(cfg, its, a.stage)
    new_id = max(its, default=0) + 1
    append("queue.jsonl", {"ts": now(), "id": new_id, "title": a.title, "stage": a.stage})
    print(f"#{new_id} added to {a.stage}")


def cmd_move(a):
    cfg, its = config(), items()
    if a.id not in its:
        sys.exit(f"No item #{a.id}")
    if a.stage not in cfg["stages"]:
        sys.exit(f"Unknown stage '{a.stage}'. Stages: {', '.join(cfg['stages'])}")
    if its[a.id]["stage"] != a.stage:
        check_limit(cfg, its, a.stage)
    append("queue.jsonl", {"ts": now(), "id": a.id, "stage": a.stage, "note": a.note})
    print(f"#{a.id} -> {a.stage}")


def cmd_run(a):
    config()
    if a.id not in items():
        sys.exit(f"No item #{a.id}")
    append("runs.jsonl", {
        "ts": now(), "id": a.id, "delegate": a.delegate, "outcome": a.outcome,
        "tokens": a.tokens, "seconds": a.seconds, "note": a.note,
    })
    print(f"run recorded for #{a.id}: {a.outcome}")


def cmd_decide(a):
    config()
    with (DIR / "decisions.md").open("a") as f:
        f.write(f"\n- {time.strftime('%Y-%m-%d')} — {a.text}\n")
    print("decision logged")


def cmd_flow(a):
    cfg, its, runs, t = config(), items(), load("runs.jsonl"), now()
    week = t - 7 * 86400
    print(f"{'stage':<20}{'items':>6}{'limit':>7}{'oldest':>9}")
    for s in cfg["stages"]:
        here = [i for i in its.values() if i["stage"] == s]
        if s == "done":
            here = [i for i in here if i["history"][-1][1] >= week]
        limit = cfg["wip_limits"].get(s)
        oldest = age(t - min(i["history"][-1][1] for i in here)) if here and s != "done" else "-"
        flag = "  AT LIMIT" if limit is not None and len(here) >= limit else ""
        label = "done (7d)" if s == "done" else s
        print(f"{label:<20}{len(here):>6}{(limit if limit is not None else '-'):>7}{oldest:>9}{flag}")

    done = [i for i in its.values() if i["stage"] == "done" and i["history"][-1][1] >= week]
    if done:
        cycle = statistics.median(i["history"][-1][1] - i["history"][0][1] for i in done)
        print(f"\nmedian cycle time, last 7 days: {age(int(cycle))} over {len(done)} items")
    waits = {}
    for i in its.values():
        h = i["history"] + [(None, t, "")]
        for (s, start, _), (_, end, _) in zip(h, h[1:]):
            if s != "done":
                waits.setdefault(s, []).append(end - start)
    if waits:
        print("median time per visit: " + ", ".join(
            f"{s} {age(int(statistics.median(v)))}" for s, v in waits.items()))

    open_ids = {i["id"] for i in its.values() if i["stage"] != "done"}
    by = {}
    for r in runs:
        by.setdefault(r["id"], []).append(r)
    lines = []
    for i in sorted(open_ids & by.keys()):
        rs = by[i]
        fails = sum(1 for r in rs if r["outcome"] != "ok")
        tok, sec = sum(r["tokens"] or 0 for r in rs), sum(r["seconds"] or 0 for r in rs)
        stuck = "  <- two or more failed runs" if fails >= 2 else ""
        lines.append(f"  #{i} {its[i]['title'][:40]}: {len(rs)} runs, {fails} failed, "
                     f"{tok} tokens, {age(sec)}{stuck}")
    if lines:
        print("\nruns on open items:\n" + "\n".join(lines))
    if a.items:
        print()
        for i in sorted(its.values(), key=lambda x: (cfg["stages"].index(x["stage"]), x["id"])):
            if i["stage"] != "done":
                print(f"  #{i['id']} [{i['stage']}, {age(t - i['history'][-1][1])}] {i['title']}")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init").set_defaults(f=cmd_init)
    s = sub.add_parser("add"); s.add_argument("title"); s.add_argument("--stage", default="inbox")
    s.set_defaults(f=cmd_add)
    s = sub.add_parser("move"); s.add_argument("id", type=int); s.add_argument("stage")
    s.add_argument("--note", default=""); s.set_defaults(f=cmd_move)
    s = sub.add_parser("run"); s.add_argument("id", type=int)
    s.add_argument("--delegate", default=""); s.add_argument("--outcome", required=True,
                                                             choices=["ok", "partial", "fail"])
    s.add_argument("--tokens", type=int); s.add_argument("--seconds", type=int)
    s.add_argument("--note", default=""); s.set_defaults(f=cmd_run)
    s = sub.add_parser("decide"); s.add_argument("text"); s.set_defaults(f=cmd_decide)
    s = sub.add_parser("flow"); s.add_argument("--items", action="store_true")
    s.set_defaults(f=cmd_flow)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
