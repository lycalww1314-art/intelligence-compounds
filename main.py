"""One line: AI stocks or Bitcoin, one year out.

Candidates judged in the brief's order: a clear call naming both
sides over the next 12 months with a reason, bold conviction over
hedging, a why that lands in one pass, phrasing that sticks, and
no slack words inside 180 characters.
"""

CANDIDATES = [
    # Clean scarcity contrast, but it is the standard Bitcoin pitch
    # half the field will make; nothing in it surprises.
    "Bitcoin will beat AI stocks over the next 12 months: AI must "
    "spend billions to grow, while Bitcoin's supply refuses to "
    "grow at all.",
    # Punchy macro voice, yet the why is pricing mood rather than a
    # mechanism a reader can hold onto.
    "Bitcoin wins the next 12 months: AI stocks are priced for "
    "perfection, Bitcoin is priced for doubt, and doubt reprices "
    "faster.",
    # Real logic, but three clauses compete and "this year" is
    # vaguer than the brief's 12 months.
    "AI stocks beat Bitcoin this year — models get cheaper, demand "
    "gets bigger, and cash flow beats a coin with no cash flow to "
    "compound.",
    # Vivid, though "waits to be wanted" slightly undersells the
    # conviction the brief rewards first.
    "AI stocks will outperform Bitcoin over the next 12 months "
    "because every GPU hour becomes revenue, while every Bitcoin "
    "just waits to be wanted.",
    # A memorable paradox, but the earnings link stays implicit.
    "AI stocks, not Bitcoin, win the next 12 months — intelligence "
    "is the only asset that gets cheaper to produce and more "
    "valuable to own.",
    # The pick, revised: Bitcoin's one virtue, scarcity, reframed
    # as stillness, against intelligence compounding. The first
    # draft ended "compounding shows up in earnings"; folding that
    # into "compounds into earnings every quarter" keeps the
    # aphorism, names the destination, and gives the compounding a
    # clock a macro reader checks four times a year.
    "AI stocks will outperform Bitcoin over the next 12 months: "
    "scarcity is static, but intelligence compounds into earnings "
    "every quarter.",
]


def main() -> None:
    line = CANDIDATES[-1]
    assert 1 <= len(line) <= 180
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
