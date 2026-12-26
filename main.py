#!/usr/bin/env python3
"""One Sentence: The Lie You Tell Yourself Every Morning.

A make.fun entry. Running this program prints exactly one sentence:
the lie, stated plainly enough that it stops working.
"""

# The lie, in one sentence. It is not "I'll do it tomorrow" -- that one
# is too easy to catch. The durable lie is subtler: it dresses avoidance
# up as patience, and treats readiness as something that happens to you
# rather than something you do.
SENTENCE = (
    "Every morning I tell myself I'll start when I feel ready, "
    "as if readiness were weather that would eventually arrive "
    "instead of a door I keep choosing not to open."
)


def morning_lie() -> str:
    """Return the lie as a single sentence."""
    return SENTENCE


def is_one_sentence(text: str) -> bool:
    """Check that the text is exactly one sentence.

    A single sentence ends with one terminal punctuation mark and
    contains no other sentence-ending punctuation before it.
    """
    stripped = text.strip()
    if not stripped or stripped[-1] not in ".!?":
        return False
    body = stripped[:-1]
    return not any(mark in body for mark in ".!?")


def main(argv: list[str] | None = None) -> None:
    """Print the lie; with --check, verify the one-sentence constraint."""
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify the output is exactly one sentence, then print it",
    )
    args = parser.parse_args(argv)

    sentence = morning_lie()
    if args.check:
        assert is_one_sentence(sentence), "the lie must fit in one sentence"
        assert "\n" not in sentence, "the lie must fit on one line"
    print(sentence)


if __name__ == "__main__":
    main()
