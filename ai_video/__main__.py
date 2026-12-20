"""CLI entry: python -m ai_video <command>"""
import argparse, json, sys
from . import core

SAMPLE = '60s → 6 scenes | hook 5s | body 40s | cta 15s | 12 shots'

def cmd_scan(args):
    rows = core.scan(); print(SAMPLE); print()
    for x in rows[:args.top]: print("  {:<22} {:>8,}  {}".format(x["name"], x["stars"], x["tag"]))

def cmd_plan(args):
    print(json.dumps({"topic": args.topic, "seconds": args.seconds, "scenes": max(1, args.seconds // 10)}, indent=2))

def main(argv=None):
    p = argparse.ArgumentParser(prog="ai_video")
    sub = p.add_subparsers(dest="cmd")
    s = sub.add_parser("scan"); s.add_argument("--top", type=int, default=5); s.set_defaults(func=cmd_scan)
    for name in ("rank", "dashboard", "monitor", "now"):
        x = sub.add_parser(name); x.add_argument("--top", type=int, default=5); x.set_defaults(func=cmd_scan)
    pl = sub.add_parser("plan"); pl.add_argument("--topic", default="demo"); pl.add_argument("--seconds", type=int, default=60); pl.set_defaults(func=cmd_plan)
    a = sub.add_parser("prompt"); a.add_argument("--subject", default="demo"); a.add_argument("--ratio", default="16:9"); a.set_defaults(func=cmd_plan)
    args = p.parse_args(argv)
    if not getattr(args, "func", None): p.print_help(); return 0
    args.func(args); return 0

if __name__ == "__main__":
    sys.exit(main())
