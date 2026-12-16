"""Reusable cold email formula (<=1000 chars) for any product.

Prints the formula and writes it to /output/entry.txt
(falling back to ./entry.txt when /output is not writable).
"""
import os

ENTRY = """USE: fill {{blanks}} (2 min), pick 1 subject, delete the rest.

SUBJECT (pick one):
1. {{first_name}}, quick idea for {{company}}
2. Saw {{trigger}} — thought of {{company}}
3. {{outcome}} in {{timeframe}}?
4. Worth a look, {{first_name}}?

Hi {{first_name}},

Saw {{company}} {{trigger: just hired/launched/expanded ___}} — congrats. Most {{role}}s say {{pain_point}} eats {{cost: hours/$ per week}}.

{{product}} helps teams like {{similar_company}} {{outcome: cut ___ by __%}} without {{objection: extra headcount / replacing your stack}}.

Open to a 15-minute look Thu or Fri? I'll map exactly how it would work for {{company}} — and say so plainly if it wouldn't.

— {{sender_name}}, {{title}}

P.S. Not your patch? A pointer to the right person helps a lot.

FOLLOW-UP (send 3 days later):
Subject: Re: {{subject_above}}
Hi {{first_name}}, floating this up. Want a 2-min teardown of how {{similar_company}} got {{outcome}}? No call needed — just reply "send" and it's yours.
"""


def self_check(text: str) -> None:
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    for n in ("1. ", "2. ", "3. ", "4. "):
        assert n in text, n
    # One clear, low-friction CTA and a useful, dated follow-up.
    assert "15-minute look Thu or Fri?" in text
    assert "FOLLOW-UP (send 3 days later)" in text
    assert 'reply "send"' in text
    assert text.count("{{") >= 12  # enough blanks to tailor in seconds
    # Subject variants stay phone-readable.
    for line in text.splitlines():
        if line[:3] in ("1. ", "2. ", "3. ", "4. "):
            assert len(line) <= 55, line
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
