"""Write the one-line 3 a.m. outage status entry to entry.txt."""

import os

ENTRY = (
    "3 a.m. status: the site is napping, the engineers are not, "
    "and your data is exactly where you left it."
)

def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
