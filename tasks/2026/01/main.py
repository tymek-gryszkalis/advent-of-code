import math
import os
from pathlib import Path

TEST_RUN = True
PART = 2
INPUT_PATH = Path(
    f"{os.environ.get('AOC_ROOT')}/2026/01/{'example.input' if TEST_RUN else 'main.input'}"
)


def main() -> None:
    inv = []
    with open(INPUT_PATH) as f:
        for file_line in f:
            inv.append(int(file_line.strip()))

    inv_set = sorted([i for i in set(inv)], key=inv.count)
    print(math.prod(inv_set[-3:] if PART == 1 else inv_set[:3]))


if __name__ == "__main__":
    main()
