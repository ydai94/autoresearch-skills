"""Read-only handoff and optional proposal / result checks. Python 3.8+."""
import argparse
from pathlib import Path
import subprocess
import sys


def check(script, root, *args):
    cmd = [sys.executable, str(Path(__file__).with_name(script)), str(root), *args]
    result = subprocess.run(cmd, capture_output=True, text=True)
    for line in result.stdout.splitlines():
        if script == "check_records.py" or args or line.lower().startswith(("warn", "fail", "block", "ledger rows", "ok   latest")):
            print(line)
    if result.returncode:
        print(f"STOP {script} failed", result.stderr.strip())
        return False
    return True


def read_ids(path):
    ids = set()
    with path.open(encoding="utf-8-sig") as stream:
        for n, line in enumerate(stream, 1):
            key = line.strip()
            if not key or key in ids:
                raise ValueError(f"{path}:{n} blank or duplicate ID {key!r}")
            ids.add(key)
    if not ids:
        raise ValueError(f"{path} has no IDs")
    return ids


def compare_ids(paths):
    expected = read_ids(paths[0])
    for path in paths[1:]:
        actual = read_ids(path)
        missing, extra = expected - actual, actual - expected
        if missing or extra:
            raise ValueError(f"{path}: missing {len(missing)} {sorted(missing)[:3]}, "
                             f"extra {len(extra)} {sorted(extra)[:3]}")
        print(f"Matched {len(actual)} IDs in {path} (order not checked)")


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("experiments", type=Path)
    parser.add_argument("--proposal", type=Path, help="proposal for check_loop.py")
    parser.add_argument("--ids", type=Path, nargs="+", metavar="FILE",
                        help="expected IDs followed by result ID files, one ID per line")
    args = parser.parse_args()
    if args.ids and len(args.ids) < 2:
        parser.error("--ids needs expected IDs and at least one result file")
    root = args.experiments.resolve()
    print(f"Records only: {root} (live jobs and authorization unknown)")
    if not check("check_records.py", root, "--summary"):
        return 1

    extra = []
    if args.proposal:
        if not args.proposal.read_text(encoding="utf-8").strip():
            raise ValueError("empty proposal")
        extra = ["--proposal", str(args.proposal.resolve())]
    if not check("check_loop.py", root, *extra):
        return 1
    if args.ids:
        compare_ids(args.ids)
    print("Review any warnings and direction blocks above before proceeding.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as error:
        sys.exit(f"STOP {error}")
