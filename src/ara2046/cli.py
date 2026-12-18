"""CLI: demo | evaluate <file.json> | grafico [path] | serve [--port N] | --version."""
import json
import sys

from .core import AGENT, PORT, VERSION, analyze, demo_result, grafico_svg
from .server import serve


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cleaned, skip = [], False
    for a in args:
        if skip:
            skip = False
        elif a == "--lang":
            skip = True
        else:
            cleaned.append(a)
    args = cleaned
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print(f"{AGENT} {VERSION}")
        elif cmd in ("--help", "help"):
            print("Usage: ara2046 demo | evaluate <file.json> | grafico [path] | serve [--port N] | --version [--lang en|pt|es]")
        elif cmd == "demo":
            print(json.dumps(demo_result(), indent=2, ensure_ascii=False))
        elif cmd == "evaluate":
            if len(args) < 2:
                raise ValueError("usage: ara2046 evaluate <file.json>")
            with open(args[1], encoding="utf-8") as fh:
                print(json.dumps(analyze(json.load(fh)), indent=2, ensure_ascii=False))
        elif cmd == "grafico":
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(grafico_svg())
            else:
                sys.stdout.write(grafico_svg())
        elif cmd == "serve":
            port = int(args[args.index("--port") + 1]) if "--port" in args else PORT
            serve(port)
        else:
            raise ValueError(f"unknown command: {cmd}")
    except (ValueError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0
