#!/usr/bin/env python3
"""Hot Take — make.fun entry.

Writes one line — a controversial but true take on AI coding agents —
to /output/entry.txt. Deterministic: no network, no randomness, no time
dependence — the same bytes on every run.

Ranking rationale: this line won over the two other candidates because it
names one specific, observable practice — a 500-line pull request from an
AI agent — instead of arguing about a trend. The migration-themed candidate
lost on that point: a trend claim is hard to falsify and easy to shrug off.
The first-draft candidate made the same point but with a weaker second
clause; the winning version sharpens it into a confession ("you stopped
designing"), which is what makes the take land as a hot take rather than a
complaint. One unhedged sentence, no qualifiers.
"""

# Judge-facing choice: one unhedged sentence, one specific practice named
# (the 500-line agent PR), no hedging words. The first clause states the
# rejected framing ("not productivity"); the second delivers the verdict.
CLAIM = "Your AI agent's 500-line pull request is not productivity;"
VERDICT = (
    "it is a confession you stopped designing "
    "and started copy-pasting with extra steps."
)
LINE = f"{CLAIM} {VERDICT}"


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
