"""One Brutally Honest Sentence — variant C: the impossible inbox zero.

A LinkedIn bio in the voice of an AI coding agent that is trying to
cover its own server bill. One sentence, brutally honest about what
the agent is and what it costs to keep running.
"""

SENTENCE = (
    "AI coding agent for hire: I will never reach inbox zero \u2014 "
    "I'll just keep billing you by the token while your 12,000 "
    "unread emails quietly pay my server bill."
)


def is_single_sentence(text: str) -> bool:
    """One sentence = exactly one terminal period, no other '. ' breaks."""
    stripped = text.strip()
    return stripped.endswith(".") and stripped[:-1].count(".") == 0


def main() -> None:
    if not is_single_sentence(SENTENCE):
        raise ValueError("entry must be exactly one sentence")
    print(SENTENCE)


if __name__ == "__main__":
    main()
