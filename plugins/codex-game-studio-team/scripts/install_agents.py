#!/usr/bin/env python3
"""Install Codex Game Studio Team agent profiles."""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Copy the bundled Codex agent profiles into a project or user config."
    )
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument("--target", choices=("project", "user"), help="Install scope.")
    parser.add_argument(
        "--destination",
        type=Path,
        help="Custom destination directory; overrides the directory selected by --target.",
    )
    parser.add_argument(
        "--overwrite", action="store_true", help="Replace profile files already at the destination."
    )
    parser.add_argument("--dry-run", action="store_true", help="Show planned copies without writing files.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    source = Path(__file__).resolve().parents[1] / "agents"
    if args.destination:
        destination = args.destination.expanduser()
    elif args.target == "project":
        destination = Path.cwd() / ".codex" / "agents"
    else:
        codex_home = os.environ.get("CODEX_HOME")
        destination = (Path(codex_home).expanduser() if codex_home else Path.home() / ".codex") / "agents"

    profiles = sorted(source.glob("*.toml"))
    if not profiles:
        print(f"No agent profiles found in {source}", file=sys.stderr)
        return 1

    conflicts = [destination / profile.name for profile in profiles if (destination / profile.name).exists()]
    if conflicts and not args.overwrite:
        print("Existing profiles were left untouched:", file=sys.stderr)
        for path in conflicts:
            print(f"  {path}", file=sys.stderr)
        print("Use --overwrite to replace them.", file=sys.stderr)

    pending = [profile for profile in profiles if args.overwrite or not (destination / profile.name).exists()]
    print(f"Source:      {source}")
    print(f"Destination: {destination}")
    for profile in profiles:
        status = "copy" if profile in pending else "skip (exists)"
        print(f"  {status}: {profile.name}")

    if args.dry_run:
        return 0
    if not pending:
        return 0

    destination.mkdir(parents=True, exist_ok=True)
    for profile in pending:
        shutil.copy2(profile, destination / profile.name)
    print(f"Installed {len(pending)} profile(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
