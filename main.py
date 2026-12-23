"""Write one unsent text message to the output file."""

import os

SENTENCE = (
    "mom i was awake when you cried in the kitchen the night "
    "after dad's funeral, i heard the kettle and everything, "
    "i'm sorry i stayed in bed instead of just sitting with you."
)


def main():
    """Write the sentence to /output/entry.txt, with a local fallback."""
    text = SENTENCE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
