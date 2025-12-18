"""Simple Click-based CLI for advent2025."""
from __future__ import annotations

import click
import advent2025.day1.runner


@click.command()
def main() -> None:
    run_day1()

def run_day1() -> None:
    """Run Day 1 solution."""
    # advent2025.day1.runner.execute(printDebug=True)
    # advent2025.day1.runner.execute("advent2025/day1/input.txt")
    # advent2025.day1.runner.execute(part=2, printDebug=True)
    # advent2025.day1.runner.execute("advent2025/day1/tester.txt", part=2, printDebug=True)
    advent2025.day1.runner.execute("advent2025/day1/input.txt", part=1)
    advent2025.day1.runner.execute("advent2025/day1/input.txt", part=2)

if __name__ == "__main__":
    main()
