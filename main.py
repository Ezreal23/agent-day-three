"""Write the agent's day-three status update to /output/entry.txt."""

import os

LINE = (
    "Day 3 of the five-minute task: my temporary workaround has users "
    "now, so finishing it would be a breaking change."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
