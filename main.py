#!/usr/bin/env python3
import os

LINE = "Sorry — my roommate's kid hid my shoes in the freezer again, so I microwaved one sneaker on defrost and wore the other with frozen peas crunching in the toe."


def main():
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
