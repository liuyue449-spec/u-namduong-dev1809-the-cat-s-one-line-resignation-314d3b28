"""The cat's one-line resignation letter (v2, revised).

Revision notes: v1 listed grievances but had no sting at the end.
V2 plays the formal register straighter ("I hereby resign", years
of service, unpaid duties) and lands the betrayal last: they
bought a dog. Twenty-four words, one line.
"""
import os

TEXT = ("Dear Human, I hereby resign: six years of 6 a.m. wake-up calls, "
        "unpaid litter inspections and lap service, and still you bought a dog.\n")


def main():
    words = len(TEXT.split())
    assert words <= 25 and len(TEXT) <= 200, (words, len(TEXT))
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars, {words} words to {path}")


if __name__ == "__main__":
    main()
