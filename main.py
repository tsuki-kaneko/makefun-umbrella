"""Entry for make.fun: Your Umbrella Broke in the Rain: One Sentence."""

import os

SENTENCE = (
    "My umbrella didn't break—it resigned on the spot after reviewing "
    "my life choices and concluding the rain was a safer workplace."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
