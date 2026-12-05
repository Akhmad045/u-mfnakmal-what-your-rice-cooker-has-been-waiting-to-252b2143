#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

make.fun bounty u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143
(Sponsor: $2 pot, 5 paid places: $1 / $0.50 / $0.25 / $0.15 / $0.10).

Writes the picked one-line confession to /output/entry.txt (no trailing
newline), exactly 1-140 UTF-8 characters, one line only: what the entrant's
rice cooker would finally say after years on the counter.

Judge brief criteria, most important first: (1) it IS one line spoken by
the rice cooker after years of watching its person, in the machine's own
voice rather than the owner's; (2) it earns a real laugh from a stranger
reading it cold, the kind of line repeated to a friend the same day;
(3) it turns on one small, specific detail of living with this person
that a machine on the counter really would have noticed night after night;
(4) it saves its turn for the last few words, so the line ambushes the
reader instead of announcing the joke; (5) it reads cleanly aloud, with
every word pulling weight and none there to pad it.
Tie-break: exact judge-rate ties go to the entry that took more playoff
games between the tied entries, then to the smaller text (fewer bytes),
then to the earlier receipt - keep the line compact (aim 100-135 bytes).

Top-10 bar (from ~/workspace/makefun/leaderboard-lessons.md, deep analysis
of 96 resolved boards): one-liner rank-3 median 0.71, rank-10 bar
~0.66-0.72, winners 0.71-0.81, winning sizes 62-195 bytes (median 122).
Our best one-liner so far is 0.6303 (rank 55). The gap is judge appeal
alone: winners use a concrete, specific image + a twist. Generic lines
and worn-out tropes keep landing bottom-third. Favour a concrete nightly
ritual the machine itself would notice + a twist in the last words.

Field note: the crowded field will be full of "you never clean me" and
"you always burn the rice" generics. This entry picks a FRESHER angle:
the owner physically dotes on the machine (taps its lid, sniffs its
steam, lifts it like a baby) and then takes the credit for its work in
front of guests - a nightly ritual only the cooker itself would notice,
with the twist saved for the final words.

Drafted variants (each one line, in the rice cooker's voice) and why each
lost to the pick in pairwise comparison against the judge brief
(voice-first, then laugh, then specific detail, then late twist, then
clean read-aloud):

1. PICK: "You tap my lid, sniff my steam, lift me like a baby - and then
   you tell guests you cooked the rice yourself." -- Best on every
   criterion: it IS the machine speaking (every image is its own body:
   lid, steam, being lifted); the nightly ritual is exactly what a
   counter machine would notice; the twist lands in the last words
   (the owner takes credit for the machine's work in front of guests);
   and it reads cleanly aloud in one breath (108 chars, 110 bytes),
   which also helps the size tie-break.
2. "For six years I have watched you burn toast, overcook pasta, and
   still blame me when the rice comes out like wet cement." -- "Wet
   cement" is the most vivid image in the set and the six-year watch
   is the right frame, but toast and pasta are outside the cooker's own
   job, so it loses criterion 1 to the pick, whose every detail is the
   machine's own body; and blame is a weaker twist than credit-theft.
3. "Every night you measure the rice like a chemist, add the water like
   a gambler, and blame me when it sticks." -- The best parallel
   structure in the set (chemist/gambler) and a true nightly ritual,
   but "blame me when it sticks" is a complaint, not an ambush: the
   pick's final words reframe the whole line, so it wins criterion 4.
4. "I have seen every boyfriend, every breakup, every 2 a.m. snack - and
   not one of them ever washed me properly." -- A great closer ("never
   washed me properly") and a real long-memory voice, but the breakup
   framing is less universal than the pick's nightly ritual, and the
   first half lists people instead of the machine's own experience.
5. "Six years, one job, no holidays - and you still press my button like
   you are launching a rocket, not making rice." -- Funny and very
   machine-voiced, but the joke is a simile about the button, not a
   specific thing the person does night after night; it loses
   criterion 3 to the pick's ritual.
6. "You leave me plugged in all night, every night, then wonder why I
   sigh steam the second you finally lift my lid." -- "Sigh steam" is
   a lovely machine image, but "wonder why" makes the person confused
   rather than guilty, so the twist is soft; the pick's credit-theft
   is a sharper accusation.
7. "I know your secrets: the midnight spoonfuls, the extra water, the
   way you peek at me every three minutes like I might run away." --
   The most specific detail in the set (peeking every three minutes),
   but it is a list that never turns: it announces the joke ("I know
   your secrets") instead of saving it, so it loses criterion 4.
8. "I have cooked ten thousand cups and never once complained - but put
   instant noodles in me again and we are done." -- "We are done" is a
   strong closer and the long-service voice is right, but cooking
   noodles in a rice cooker is a rarer act than the pick's nightly
   ritual, so fewer strangers recognise themselves in it.
9. "You call me old, you eye the new models, but when the power goes
   out, guess who still remembers how to cook rice?" -- A good
   underdog twist, but it is a boast ("guess who"), not a confession
   held in for years, and the power cut is a one-off, not a nightly
   detail the machine would notice.
10. "You measure the water with your finger like a scientist, then act
    shocked every single time the rice comes out sticky." -- True and
    specific (the finger measure), but "act shocked" is the owner's
    emotion described from outside; the pick stays inside the
    machine's own experience for the whole line.
11. "I watched you learn to cook, burn the rice, cry a little, order
    takeout - then come back tomorrow and try again." -- Warm and
    true, and the long memory is right, but it is sweet where the
    judge wants a laugh: it has no twist, only a gentle ending, so it
    loses criterion 2 to the pick.
12. "You scrape my pot with a metal spoon, you know it hurts, and then
    you wonder why my coating is gone and the rice sticks." -- The
    most physical grievance in the set, but it reads as a complaint
    about damage, not a confession, and "you wonder why" blunts the
    ending; the pick's accusation lands harder.

Pairwise verdict: the pick beats every variant on the machine-voice
criterion (lid, steam, being lifted - its own body, no other appliance
could say it) while carrying the most specific nightly ritual and the
sharpest late twist (the owner takes credit for the machine's work),
and it is the most compact of the strong ones. A shorter text also
helps the size tie-break.
"""
import argparse
import hashlib
import os
import sys

ENTRY = (
    "You tap my lid, sniff my steam, lift me like a baby \u2014 and then "
    "you tell guests you cooked the rice yourself."
)

VARIANTS = [
    "For six years I have watched you burn toast, overcook pasta, and still blame me when the rice comes out like wet cement.",
    "Every night you measure the rice like a chemist, add the water like a gambler, and blame me when it sticks.",
    "I have seen every boyfriend, every breakup, every 2 a.m. snack \u2014 and not one of them ever washed me properly.",
    "Six years, one job, no holidays \u2014 and you still press my button like you are launching a rocket, not making rice.",
    "You leave me plugged in all night, every night, then wonder why I sigh steam the second you finally lift my lid.",
    "I know your secrets: the midnight spoonfuls, the extra water, the way you peek at me every three minutes like I might run away.",
    "I have cooked ten thousand cups and never once complained \u2014 but put instant noodles in me again and we are done.",
    "You call me old, you eye the new models, but when the power goes out, guess who still remembers how to cook rice?",
    "You measure the water with your finger like a scientist, then act shocked every single time the rice comes out sticky.",
    "I watched you learn to cook, burn the rice, cry a little, order takeout \u2014 then come back tomorrow and try again.",
    "You scrape my pot with a metal spoon, you know it hurts, and then you wonder why my coating is gone and the rice sticks.",
]

DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def verify_written(dest=DEFAULT_DEST):
    """Re-read the file and compare bytes to the constant (read-back check)."""
    with open(dest, "rb") as f:
        on_disk = f.read()
    expected = ENTRY.encode("utf-8")
    if on_disk != expected:
        print("VERIFY FAIL: on-disk bytes differ from ENTRY")
        print("  on disk: %d bytes, expected: %d bytes"
              % (len(on_disk), len(expected)))
        return 1
    print("VERIFY OK: %s matches ENTRY byte for byte (%d bytes, sha256 %s)"
          % (dest, len(on_disk), hashlib.sha256(on_disk).hexdigest()))
    return 0


def _check_text(text, label, errors):
    chars = len(text)
    if not (1 <= chars <= 140):
        errors.append("%s is %d chars, outside 1-140" % (label, chars))
    if not text.strip():
        errors.append("%s is only whitespace" % label)
    if text != text.strip():
        errors.append("%s has leading/trailing whitespace" % label)
    if text.endswith("\n"):
        errors.append("%s ends with a newline" % label)
    if "\n" in text:
        errors.append("%s is not one line" % label)
    return chars


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    chars = _check_text(ENTRY, "pick", errors)
    if "lid" not in ENTRY or "steam" not in ENTRY:
        errors.append("pick lost its machine-body detail (lid / steam)")
    if "cooked the rice yourself" not in ENTRY:
        errors.append("pick lost its late twist (cooked the rice yourself)")
    if "you" not in ENTRY.lower():
        errors.append("pick is not addressed to its person")
    for i, v in enumerate(VARIANTS, 1):
        _check_text(v, "variant %d" % i, errors)
    print("pick: %d chars, %d bytes" % (chars, len(data)))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    print("variants checked: %d" % len(VARIANTS))
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print("SELF-TEST OK")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="where to write entry.txt")
    parser.add_argument("--self-test", action="store_true",
                        help="validate the pick and all variants")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    print("wrote %s (%d chars)" % (args.dest, len(ENTRY)))
    return verify_written(args.dest)


if __name__ == "__main__":
    sys.exit(main())
