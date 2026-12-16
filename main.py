"""Reusable cold email formula (<=1000 chars) for any product.

Prints the formula and writes it to /output/entry.txt
(falling back to ./entry.txt when /output is not writable).
"""
import os

ENTRY = """SUBJECT (pick one):
1. Quick question, {{first_name}}
2. Idea for {{company}}
3. {{product}} for {{company}}?

Hi {{first_name}},

I noticed {{company}} is growing. Many {{role}}s struggle with {{pain_point}}, and {{product}} helps teams like {{similar_company}} achieve {{outcome}}.

Would you be open to a short call this week to see if it could help {{company}} too?

Best,
{{sender_name}}

FOLLOW-UP:
Hi {{first_name}}, just following up on my note above. Happy to share more detail if useful.
"""


def self_check(text: str) -> None:
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    for section in ("SUBJECT", "FOLLOW-UP", "{{first_name}}", "{{company}}",
                    "{{product}}", "{{pain_point}}", "{{outcome}}"):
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
