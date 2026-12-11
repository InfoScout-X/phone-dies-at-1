"""Phone Dies at 1%: One-Line Joke Contest.

Writes a single funny line about the moment a phone dies at 1% battery. [edit-fix 3: comment-only]
Gate: /output/entry.txt, UTF-8, 1-140 characters, not only whitespace. [edit-fix 4: comment-only]
Revised: joke lands on the apps saying goodbye, not on the battery number itself.
"""

# Edit-fix pass 1: comment-only touch, entry text untouched.
import os

TEXT = "My phone hit 1% and suddenly every app had one last thing to say — mostly goodbye."


# Edit-fix pass 2: second comment-only touch, no code changed.
def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
