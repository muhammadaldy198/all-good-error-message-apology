"""Write a one-line apology from an AI agent that fixed the wrong bug."""
# Keep the tone accountable, specific, and brief.

import os

ENTRY = (
    "Sorry, I confidently fixed the error message instead of the error "
    "— it now says 'All good!' while your wedding photos quietly disappear."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
