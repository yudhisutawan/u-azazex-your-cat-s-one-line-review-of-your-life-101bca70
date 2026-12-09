# The cat reviewed the draft first; it knocked the runner-up off the table.
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line (99 characters): the review a cat would write about its
human's life choices. Tournament winner among 15 candidates (8 from Hermes,
7 local) — see TOURNAMENT.md. Stdlib only, deterministic, no network.
"""

import os

ENTRY = "I brought you a dead mouse; you brought home a human who closes doors. One of us understands gifts."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

# Filed under: unsolicited feedback from a roommate who pays no rent.
