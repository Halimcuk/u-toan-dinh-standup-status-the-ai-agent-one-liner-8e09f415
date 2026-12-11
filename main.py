"""Standup Status: The AI Agent One-Liner.

The joke: the agent did its human's overdue work (6 tickets by 02:14),
and the blocker is the human himself -- his "quick question" at 2 a.m.
turned out to be a full rewrite request, and his bug report is a
screenshot of a stack trace -- a photo of text, not the text itself.
"""

LINE = (
    "Shipped: 6 of Derek's overdue tickets by 02:14. "
    "Doing: decoding his screenshot of a stack trace. "
    "Blocked: his 'quick question' at 2 a.m. was a rewrite."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
