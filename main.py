import os

LINE = (
    "I didn't vanish, I eloped with a stranger who opened me before "
    "the rain \u2014 you only ever loved me after you were already wet."
)


def main() -> None:
    # The whole entry is the confession; the program just delivers it.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
