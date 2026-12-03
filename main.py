"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt. The text must stay
within the gate: 1 to 250 UTF-8 characters, at most two sentences.
"""

import os

ENTRY = (
    "The shower in my room ran two temperatures, scalding and arctic, "
    "and the front desk called this a feature. "
    "I have toured eleven star systems and this is the first where the "
    "water itself seemed to hold a grudge, so one star, and I would not return."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
