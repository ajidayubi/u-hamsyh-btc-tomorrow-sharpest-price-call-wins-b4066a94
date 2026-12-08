"""BTC Tomorrow: Sharpest Price Call Wins.

One small program: it writes a single two-sentence BTC call for tomorrow,
9 December 2026, to /output/entry.txt. The text is fixed at build time from
research done on 8 December 2026 (Finnhub, CoinGecko, Reuters, Fed calendar)
and the program does no network access at run time.

The call, in prose: Bitcoin is bouncing off a weekend washout low of $40,875
and sits near $47,500, but the bounce already ran as far as $48,767 on
7 December. Tomorrow the FOMC announces its decision at 2pm ET with a new
dot plot, and a 25-basis-point hike is about 95% priced in, so the only
fresh information the statement can carry is hawkish. A faded bounce is the
committed direction: close 9 December near $45,000, dead on a daily close
above the 7 December high of $48,767.
"""

import os

CALL = (
    "Bitcoin fades its bounce from the $40,875 weekend washout into "
    "tomorrow's FOMC decision and closes 9 December near $45,000: a "
    "25-basis-point hike is about 95% priced in, so the only fresh news "
    "the 2pm ET statement and dot plot can deliver is hawkish, and a "
    "bounce that already ran to $48,767 has no cushion left. Dead if BTC "
    "closes a day above $48,767, the 7 December high."
)


def main():
    text = CALL
    assert 1 <= len(text) <= 400, f"entry is {len(text)} chars, gate is 1-400"
    assert text.strip(), "entry must not be only whitespace"
    sentences = [s for s in text.split(".") if s.strip()]
    assert len(sentences) == 2, f"entry must be 2 sentences, got {len(sentences)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
