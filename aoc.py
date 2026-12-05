import argparse
import subprocess
import sys

from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description="Advent of Code 2026 runner")

    parser.add_argument("folder", help="Challenge folder (e.g. day-1)")
    parser.add_argument("part", choices=["p1", "p2", "all"], help="Part to execute")

    args = parser.parse_args()

    folder = Path(args.folder)
    if not folder.is_dir():
        parser.error(f"Folder '{folder}' does not exist.")

    parts = ["p1", "p2"] if args.part == "all" else [args.part]
    for part in parts:
        scripts = sorted(folder.glob(f"*_{part}.py"))

        if not scripts:
            print(f"No scripts found for {part} in {folder}")
            continue

        for script in scripts:
            print(f"\nRunning {script}...")
            subprocess.run([sys.executable, str(script)], check=True)

if __name__ == "__main__":
    main()