"""The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call.

Writes one original excuse, in the router's own deadpan voice, to
/output/entry.txt for the make.fun judged-artifact harness. Falls back
to ./output/entry.txt when /output is not writable (local runs).
"""
import os

LINE = (
    "Sorry, I dropped your call settling a bandwidth fight between the "
    "fridge and 14 smart bulbs, all convinced they're the main character."
)


def main() -> None:
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            dst = os.path.join(out_dir, "entry.txt")
            with open(dst, "w", encoding="utf-8") as f:
                f.write(LINE)
            print(f"wrote {dst} ({len(LINE)} characters)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
