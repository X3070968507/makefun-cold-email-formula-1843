"""Reusable cold email formula (<=1000 chars) for any product.

Prints the formula and writes it to /output/entry.txt
(falling back to ./entry.txt when /output is not writable).
"""
import os

ENTRY = """SUBJECT (pick one):
1. {{first_name}}, quick idea for {{company}}
2. Saw {{trigger}} — thought of {{company}}
3. {{outcome}} in {{timeframe}}?
4. Worth a look, {{first_name}}?

Hi {{first_name}},

Saw {{company}} {{trigger: just hired/launched/expanded ___}} — congrats. Most {{role}}s I speak with say {{pain_point}} quietly eats {{cost: hours/$ per week}}.

{{product}} helps teams like {{similar_company}} {{outcome: cut ___ by __%}} without {{objection: extra headcount / replacing your stack}}.

Would you be open to a short call this week to see if it could help {{company}} too?

Best,
{{sender_name}}

FOLLOW-UP:
Hi {{first_name}}, just following up on my note above. Happy to share more detail if useful.
"""


def self_check(text: str) -> None:
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    for n in ("1. ", "2. ", "3. ", "4. "):
        assert n in text, n
    for section in ("SUBJECT", "FOLLOW-UP", "{{first_name}}", "{{company}}",
                    "{{product}}", "{{pain_point}}", "{{outcome}}", "{{trigger",
                    "{{cost:", "{{similar_company}}", "{{timeframe}}"):
        assert section in text, section


def main() -> None:
    self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY, end="")
    print(f"\n[{len(ENTRY)} chars -> {path}]")


if __name__ == "__main__":
    main()
