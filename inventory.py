"""Collect a minimal, local system inventory and print versioned JSON."""

from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import sys
from pathlib import Path


def collect_inventory(disk_path: Path) -> dict:
    """Collect system basics and usage for the volume containing disk_path."""
    disk = shutil.disk_usage(disk_path)
    return {
        "schema_version": 1,
        "system": {
            "os": platform.system() or None,
            "architecture": platform.machine() or None,
            "python": platform.python_version(),
        },
        "cpu": {"logical_count": os.cpu_count()},
        "disk": {
            "total_bytes": disk.total,
            "used_bytes": disk.used,
            "free_bytes": disk.free,
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--disk-path",
        type=Path,
        default=Path("."),
        help="Existing path on the volume to inspect (default: current directory).",
    )
    args = parser.parse_args(argv)
    try:
        inventory = collect_inventory(args.disk_path)
    except OSError:
        print(
            "Cannot read disk usage. Choose an existing, accessible path.",
            file=sys.stderr,
        )
        return 1
    print(json.dumps(inventory, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
