"""Simple Click-based CLI for advent2025."""
from __future__ import annotations

import click
import advent2025.day1.runner
import advent2025.day2.runner


@click.command()
@click.option('--day', default=2, help='Day of advent to run')
def main(day) -> None:
    click.echo(f"Running Advent of Code, Day {day}")
    match day:
        case 1:
            run_day1()
        case 2:
            run_day2()
            

def run_day1() -> None:
    """Run Day 1 solution."""
    # advent2025.day1.runner.execute(printDebug=True)
    # advent2025.day1.runner.execute("advent2025/day1/input.txt")
    # advent2025.day1.runner.execute(part=2, printDebug=True)
    # advent2025.day1.runner.execute("advent2025/day1/tester.txt", part=2, printDebug=True)
    advent2025.day1.runner.execute("advent2025/day1/input.txt", part=1)
    advent2025.day1.runner.execute("advent2025/day1/input.txt", part=2)

def run_day2() -> None:
    # advent2025.day2.runner.execute()
    advent2025.day2.runner.execute("advent2025/day2/input.txt", part=1, printDebug=False)
    # advent2025.day2.runner.execute("advent2025/day2/input.txt", part=2)

if __name__ == "__main__":
    main()
