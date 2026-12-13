"""Your Wallet the Day After Payday: one honest line, in the wallet's voice.

The joke is the inventory: yesterday a whole paycheck, today a list of
receipts. Specific amounts and purchases carry the specificity the brief
asks for -- rent, the cousin's wedding envelope, the unplayed Steam games.
"""

LINE = (
    "Yesterday I held your whole paycheck. Today I'm $6.42, a $900 rent "
    "receipt, a $50 cousin's-wedding envelope, and three Steam games "
    "you'll never install. We had a run."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert "$" in LINE  # the brief wants a specific amount, not a vague joke
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()
