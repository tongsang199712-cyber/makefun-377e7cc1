"""Write the houseplant's one-sentence excuse to entry.txt."""
import os

LINE = (
    "In my defense, you left me with a house-sitter named Greg, "
    "and Greg diligently watered the plastic plant twice a day."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
