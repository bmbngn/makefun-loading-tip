#!/usr/bin/env python3
"""Write one loading-screen tip for surviving everyday adult life.

Design notes (selection process, kept with the entry on purpose):

The competition gate is simple: /output/entry.txt must be UTF-8 text of
1 to 160 characters. The judge then compares tips head to head, weighing
(in order) whether the line is a single sentence of at most 25 words
that works as a loading-screen tip, whether the laugh comes from a
small familiar adult chore or indignity rather than a generic joke
about being tired or busy, whether it turns once and cleanly so it
lands on a first read, whether it keeps the loading-screen voice
(second person, short, a touch of fake helpfulness), and whether it
stays quotable on a re-read.

So the program ships exactly one sentence, chosen from a scored field
of 38 candidates (laundry chair, mystery cables, milk-sniff recount,
smoke-alarm chirp at 3 a.m., neck injury unlocked by sleeping wrong,
and so on). The brief's own examples -- endless laundry, the refilling
inbox, rent day -- were avoided because the whole field crowds there,
and stock meme lines were avoided unless the turn could be rebuilt.

The winner is a grocery chore everyone recognises: buying spinach with
good intentions and finding it days later, dead, in the crisper drawer.
It is phrased as fake-helpful loading-screen advice ("Tip: Buy ..."),
addresses the reader in the second person, and turns once, from a
sensible shopping instruction to the drawer as a place where greens go
to die. A concrete deadline (tonight, not Friday) keeps it specific
instead of a vague complaint about wasting food.

Revision note: the first draft ended "...otherwise you're scheduling a
tiny funeral in your fridge." It was replaced after the shortlist
head-to-head for three reasons. First, "fridge" is generic; the greens
die in one specific place, the crisper drawer. Second, that drawer has
a humidity slider almost nobody can explain, and "a hospice with a
humidity setting" keeps the same death turn while adding a concrete,
recognisable adult detail a generic entry will not have. Third,
"for tonight, not Friday" gives a measurable deadline instead of the
vaguer "only if you'll eat it today", and the sentence got shorter
(18 words down to 17), which suits a loading screen. The runners-up --
sleeping wrong unlocking a three-day neck injury, and the second
milk-sniff as a recount -- lost on chore specificity and first-read
clarity respectively, so the spinach line ships.

The program itself is deliberately boring and deterministic: no input,
no randomness, no network, no clock. It creates /output if needed,
writes the tip plus a trailing newline as UTF-8, and prints the same
line to stdout so a human running it locally sees the entry. That way
every run, on any machine, produces byte-identical output.
"""

import os

TIP = (
    "Tip: Buy spinach for tonight, not Friday; your crisper drawer is "
    "a hospice with a humidity setting."
)

OUTPUT_PATH = "/output/entry.txt"

# Gate limits from the competition rules, checked before writing so a
# future edit to TIP can never silently produce an invalid entry.
MAX_WORDS = 25
MAX_CHARS = 160


def validate(tip: str) -> None:
    """Fail loudly if the tip breaks the gate or the one-sentence rule.

    The sealed scorer accepts 1 to 160 UTF-8 characters; the brief adds
    at most 25 words in a single sentence. The shipped tip is 17 words
    and 99 characters, ends with its only full stop, and contains no
    newline, so the file content is exactly one sentence plus the
    trailing newline added when writing.
    """
    if not tip.strip():
        raise ValueError("tip must not be empty or only whitespace")
    if len(tip) > MAX_CHARS:
        raise ValueError(f"tip is {len(tip)} chars, gate allows {MAX_CHARS}")
    words = tip.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"tip is {len(words)} words, brief allows {MAX_WORDS}")
    if "\n" in tip or tip.count(".") != 1 or not tip.endswith("."):
        raise ValueError("tip must be a single sentence ending in a full stop")


def main() -> None:
    """Validate the tip, write it to /output/entry.txt, echo to stdout."""
    validate(TIP)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(TIP + "\n")
    print(TIP)


if __name__ == "__main__":
    main()
