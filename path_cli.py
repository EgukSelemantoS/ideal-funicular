#!/usr/bin/env python3
"""Print information about a filesystem path.

Usage: python path_cli.py PATH [--absolute] [--json]
"""
import argparse
import json
import sys
from pathlib import Path


def describe(path: Path) -> dict:
    kind = "missing"
    if path.is_symlink():
        kind = "symlink"
    elif path.is_dir():
        kind = "directory"
    elif path.is_file():
        kind = "file"
    info = {
        "path": str(path),
        "exists": path.exists(),
        "type": kind,
        "name": path.name,
        "suffix": path.suffix,
        "parent": str(path.parent),
    }
    if path.is_file():
        info["size"] = path.stat().st_size
    return info


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Show information about a path.")
    parser.add_argument("path", help="Path to inspect")
    parser.add_argument("-a", "--absolute", action="store_true", help="Resolve to an absolute path")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args(argv)

    path = Path(args.path).expanduser()
    if args.absolute:
        path = path.resolve()
    info = describe(path)

    if args.json:
        print(json.dumps(info, indent=2))
    else:
        for key, value in info.items():
            print(f"{key}: {value}")
    return 0 if info["exists"] else 1


if __name__ == "__main__":
    sys.exit(main())
