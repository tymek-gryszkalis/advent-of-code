import os
from pathlib import Path

TEST_RUN = False
PART = 2
INPUT_PATH = Path(
    f"{os.environ.get('AOC_ROOT')}/2026/02/{'example.input' if TEST_RUN else 'main.input'}"
)

PATTERN = "roygbv"


def sort_by_pattern(priority: str, to_sort: str) -> list[str]:
    prDict = {priority[i]: i for i in range(len(priority))}
    prDict[priority[0]] = len(priority)

    return sorted(to_sort, key=lambda ele: prDict[ele], reverse=True)


def main() -> None:
    program = INPUT_PATH.read_text().strip()
    if PART == 2:
        program = sort_by_pattern(PATTERN, program)

    distances_cache = {}
    for start in PATTERN:
        for target in PATTERN:
            distance = (PATTERN.index(target) - PATTERN.index(start)) % len(PATTERN)
            distances_cache[(start, target)] = (
                len(PATTERN) if not distance else distance
            )

    sum_of_steps = 0
    current = PATTERN[0]
    for step in program:
        sum_of_steps += distances_cache[(current, step)]
        current = step
    print(sum_of_steps)


if __name__ == "__main__":
    main()
