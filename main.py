"""Write the fridge's one-line complaint to /output/entry.txt."""

import os

LINE = (
    "He opens me at 2 a.m., stares like I owe him money, sighs at the "
    "leftovers I kept cold for him, then orders takeaway anyway."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
