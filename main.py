"""One-liner entry for The Solana One-Liner Open.

The whole point of this entry is a single sentence that makes Solana's
speed and cost feel concrete: money moving around the planet in roughly
a second, for less than a cent. Running this script writes that one
sentence to /output/entry.txt, which is what the bounty judges read.
"""

import os

# The entry itself: one sentence, kept as a single line on purpose.
ONE_LINER = (
    "Send money across the world on Solana and it lands in about a second, "
    "for less than a penny \u2014 quicker than typing 'sent'."
)


def check_line(line):
    """Make sure the entry is a usable one-liner before writing it out."""
    if not line or not line.strip():
        raise ValueError("one-liner must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("one-liner must be a single line")
    # Gate: the bounty reads one sentence, so keep it between 1 and 200
    # characters — short enough to be a one-liner, long enough to say something.
    if not 1 <= len(line) <= 200:
        raise ValueError("one-liner must be between 1 and 200 characters")
    return line


def main():
    line = check_line(ONE_LINER)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print("Wrote one-liner (%d characters) to /output/entry.txt" % len(line))


if __name__ == "__main__":
    main()
