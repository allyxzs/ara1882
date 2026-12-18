"""CLI: demo | schedule <file.json> | grafico [path] | serve | --version."""
import json
import sys

from . import __version__
from .core import analyze, demo_text, grafico_svg
from .server import serve


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cleaned, skip = [], False
    for arg in args:
        if skip:
            skip = False
        elif arg == "--lang":
            skip = True
        else:
            cleaned.append(arg)
    args = cleaned
    if not args:
        print("usage: ara1882 demo | schedule <file.json> | grafico [path] | serve | --version [--lang en|pt|es]")
        return 2
    cmd = args[0]
    if cmd in ("--version", "version"):
        print(f"ara1882 {__version__}")
    elif cmd == "demo":
        sys.stdout.write(demo_text())
    elif cmd == "schedule":
        if len(args) < 2:
            print("usage: ara1882 schedule <file.json>", file=sys.stderr)
            return 2
        with open(args[1], encoding="utf-8") as fh:
            print(json.dumps(analyze(json.load(fh)), ensure_ascii=False, indent=2))
    elif cmd == "grafico":
        svg = grafico_svg()
        if len(args) >= 2:
            with open(args[1], "w", encoding="utf-8") as fh:
                fh.write(svg)
        else:
            sys.stdout.write(svg)
    elif cmd == "serve":
        serve()
    else:
        print(f"unknown command {cmd}", file=sys.stderr)
        return 2
    return 0
