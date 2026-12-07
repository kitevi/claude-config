#!/usr/bin/env python3
"""Apply ./settings.json onto ~/.claude/settings.json deterministically.

Merge rules (idempotent; running twice changes nothing):
  - dict  -> merged recursively
  - list  -> union, existing order kept, new items appended (permissions.deny etc.)
  - other -> value from this repo wins
Keys not in this repo's settings.json are left untouched.

Usage:
  ./apply.py            apply (writes a timestamped .bak first if the file changes)
  ./apply.py --check    show diff, exit 1 if changes would be made
  ./apply.py --target P use another settings file (default ~/.claude/settings.json)
"""
import argparse, difflib, json, shutil, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def merge(cur, new):
    if isinstance(cur, dict) and isinstance(new, dict):
        out = dict(cur)
        for k, v in new.items():
            out[k] = merge(cur[k], v) if k in cur else v
        return out
    if isinstance(cur, list) and isinstance(new, list):
        return cur + [x for x in new if x not in cur]
    return new


def dump(o):
    return json.dumps(o, indent=2, ensure_ascii=False) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--target", default=str(Path.home() / ".claude" / "settings.json"))
    a = ap.parse_args()
    target = Path(a.target).expanduser()
    desired = json.loads((HERE / "settings.json").read_text())
    current = json.loads(target.read_text()) if target.exists() else {}
    before, after = dump(current), dump(merge(current, desired))
    if before == after:
        print("up to date:", target)
        return 0
    sys.stdout.writelines(difflib.unified_diff(before.splitlines(True), after.splitlines(True), "current", "desired"))
    if a.check:
        return 1
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        bak = target.with_name(f"{target.name}.bak.{time.strftime('%Y%m%d%H%M%S')}")
        shutil.copy2(target, bak)
        print("backup:", bak)
    target.write_text(after)
    print("applied:", target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
