#!/usr/bin/env python3
"""Hot Take — make.fun entry.

Writes one line — a controversial but true take on AI coding agents —
to /output/entry.txt. Deterministic: no network, no randomness, no time
dependence — the same bytes on every run.
"""

LINE = (
    "Your AI agent's 500-line pull request is not productivity; it is a "
    "confession you stopped designing and started copy-pasting with extra steps."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
