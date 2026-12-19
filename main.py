"""Write one short excuse line to /output/entry.txt."""

import os

LINE = (
    "Sorry, I joined so early I convinced myself you'd already "
    "finished, so I proudly went back to work."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
