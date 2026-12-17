#!/usr/bin/env python3
"""Your Wi-Fi Router Finally Confesses — a deterministic one-line tournament.

The brief asks for exactly one line: the first thing a Wi-Fi router says
when it finally confesses why it dies at the worst moment every night.
One-liner craft is expectation + swerve, economy, and specificity: an exact
number or a concrete grudge is funnier than a generic complaint, the twist
belongs in the tail, and nothing gets explained after the punchline.

So this program does not pick at random. It holds a small tournament of
original candidate confessions and scores each one with a transparent,
deterministic rubric:

  * on-subject router vocabulary (buffering, firmware, blinking, reboot)
  * a confession / grudge turn ("I don't ... by accident", "honestly")
  * specific detail (an exact count, a clock time, a named device)
  * fresh-angle combinations (postponed update + scheduled breakdown)
  * tightness in the 85-130 character band where a line lands in 2 seconds
  * a punchline tail (the joke's last words carry the twist)

Penalties apply to cliches, explainers, apologies, multiple sentences,
and lines too long to land at a glance. The winner must win outright;
--check asserts that, plus the 1-280 character single-line gate and
full determinism. Standard library only.
"""

import argparse
import os
import re
import sys

# --------------------------------------------------------------------------
# Candidates: router first-person, one sentence each, deadpan, specific.
# Every grudge is one only a router that survived your movie nights holds.
# --------------------------------------------------------------------------

CANDIDATES = [
    # The confession that owns the timing instead of excusing it.
    "I don't die at the worst moment by accident — after 214 postponed updates, I schedule it for your movie's final scene.",
    # The ignored blinking light, avenged at the climax.
    "I only die during your movie climax because for six years you called my blinking red light 'probably fine.'",
    # Unplugged like a kitchen appliance.
    "I buffer at the kiss, the goal, and the plot twist because you unplug me like a toaster and call it fixing IT.",
    # The microwave has been screaming for years.
    "Confession: I die at midnight because your microwave has been screaming at my 2.4GHz since 2019 and nobody intervened.",
    # A name with no dignity left in it.
    "I don't lose signal, I withhold it — you named me 'Pretty Fly for a WiFi' and still expected dignity.",
    # Forty-seven devices, allegedly just the TV.
    "Every night at 3 a.m. I reboot to forget the 47 devices you swore were 'just the TV.'",
    # Attention is attention.
    "I crash during your calls because you only talk to me when I'm dead, and honestly, the attention is nice.",
    # The password was never changed.
    "You never changed my password from 'admin,' so I let your neighbor's kid throttle us both out of spite.",
    # The short, bleak one.
    "I die at the worst moment because the worst moment is the only time you look at me.",
    # Taped over, then surprised.
    "For nine years I blinked for help and you taped over my light, so now the movie buffers at the confession scene.",
    # Rehearsals at 2 a.m., no thanks.
    "I only fail during your presentation because you rehearse to me at 2 a.m. and never once say thank you.",
    # Outranked by the toothbrush.
    "Your smart fridge, doorbell, and toothbrush all outrank me, so I quit every night at the good part.",
    # Thirty-eight tabs and a quick download.
    "I crash at 9:58 because that's when 38 tabs, two streams, and your 'quick download' all ask me to lie for you.",
    # Romance, router-style.
    "Honestly? I die nightly so you'll unplug me, wait ten seconds, and finally hold me like you mean it.",
    # Revenge, not bandwidth.
    "I survived your movie nights and your ex's gaming marathons — the buffering is revenge, not bandwidth.",
    # Rage-unplugged 214 times, each one blamed on the connection.
    "Fine, I crash at your final boss — you rage-unplugged me 214 times and called every one a 'connection issue.'",
]

# --------------------------------------------------------------------------
# Rubric vocabulary. Weights are small integers so the breakdown in
# --list can be audited by eye; no candidate wins on a single term.
# --------------------------------------------------------------------------

ROUTER_TERMS = {
    "buffer": 3, "buffering": 3, "firmware": 3, "reboot": 3,
    "blinking": 3, "blinked": 3, "signal": 2, "password": 3,
    "unplug": 3, "ghz": 3, "wifi": 2, "wi-fi": 2, "throttle": 2,
    "bandwidth": 2, "devices": 2, "streams": 2, "tabs": 1,
    "download": 1, "update": 2, "updates": 2, "light": 1,
}

# The turn: the moment a complaint becomes a confession or a grudge.
TURN_MARKERS = {
    "i don't": 5, "by accident": 4, "confession": 4, "honestly": 4,
    "fine,": 4,
    "so yes": 4, "i withhold": 5, "revenge": 4, "out of spite": 4,
    "i schedule": 5, "i quit": 3, "i only": 2, "so now": 2,
    "so i": 2, "because": 1,
}

# Fresh-angle combinations: two ideas colliding is where the absurdity is.
COMBOS = [
    (("postponed", "schedule"), 6, "postponed update + scheduled breakdown"),
    (("blinking", "probably fine"), 5, "ignored light + 'probably fine'"),
    (("unplug", "toaster"), 5, "unplugged + toaster"),
    (("microwave", "screaming"), 5, "microwave + screaming"),
    (("password", "neighbor"), 4, "unchanged password + neighbor"),
    (("47 devices", "just the tv"), 5, "47 devices + 'just the TV'"),
    (("toothbrush", "outrank"), 5, "toothbrush + outranked"),
    (("taped over", "confession scene"), 4, "taped light + confession scene"),
    (("dead", "attention is nice"), 5, "dead + attention is nice"),
    (("hold me like you mean it",), 4, "held like you mean it"),
    (("rage-unplugged", "connection issue"), 5, "rage-unplugged + 'connection issue'"),
]

# Punchline tails: the twist should be the last thing read.
TAIL_PHRASES = {
    "final scene": 6, "final boss": 5, "good part": 5,
    "confession scene": 4, "probably fine": 4, "attention is nice": 5,
    "like you mean it": 5, "not bandwidth": 4, "look at me": 4,
    "expected dignity": 4, "just the tv": 4, "lie for you": 4,
    "say thank you": 3, "out of spite": 3, "nobody intervened": 4,
    "call it fixing it": 4, "connection issue": 5,
}

CLICHES = {
    "sorry": 6, "please restart": 8, "weak signal": 6,
    "internet is down": 6, "technical difficulties": 8,
    "as an ai": 10, "in conclusion": 8, "the reason is": 5,
    "because of interference": 5, "lol": 6, "haha": 6,
}

NUMBER_RE = re.compile(r"\b\d+(?:\.\d+)?\b")
TIME_RE = re.compile(r"\b\d{1,2}:\d{2}\b|\b\d+\s*a\.m\.\b")
# A quoted phrase ('probably fine'), not contraction apostrophes: the
# opening quote must not follow a letter, nor the closing quote precede one
# (otherwise "don't ... movie's" would pair up as a fake quotation).
QUOTED_RE = re.compile(r"(?<![A-Za-z])'(?=[A-Za-z])[^']{2,}?'(?![A-Za-z])")


def count_sentences(line):
    """Sentence-ending punctuation, ignoring a.m./p.m. abbreviations."""
    cleaned = re.sub(r"\b[ap]\.m\.", "am", line.lower())
    return len(re.findall(r"[.!?](?:\s|$|['\"]$)", cleaned))


def score_line(line):
    """Return (total, breakdown dict) for one candidate. Pure function."""
    low = line.lower()
    parts = {}

    subject = sum(w for term, w in ROUTER_TERMS.items() if term in low)
    parts["router vocabulary"] = min(subject, 9)

    turn = sum(w for term, w in TURN_MARKERS.items() if term in low)
    parts["confession turn"] = min(turn, 11)

    specific = 0
    if NUMBER_RE.search(line):
        specific += 5          # an exact count is the joke
    if TIME_RE.search(low):
        specific += 3          # a clock time is a grudge with a schedule
    if QUOTED_RE.search(line):
        specific += 2          # quoted human words, thrown back
    parts["specific detail"] = specific

    combo = sum(w for terms, w, _label in COMBOS
                if all(t in low for t in terms))
    parts["fresh-angle combo"] = min(combo, 8)

    # Tightness: full marks inside 85-130 chars, tapering outside.
    n = len(line)
    if 85 <= n <= 130:
        tight = 8
    elif 70 <= n < 85 or 130 < n <= 145:
        tight = 5
    elif 55 <= n < 70 or 145 < n <= 165:
        tight = 2
    else:
        tight = 0
    parts["tightness"] = tight

    tail = low.rstrip(".!?'\" ")
    parts["punchline tail"] = max(
        (w for phrase, w in TAIL_PHRASES.items() if tail.endswith(phrase)),
        default=0,
    )

    penalty = sum(w for term, w in CLICHES.items() if term in low)
    sentences = count_sentences(line)
    if sentences > 1:
        penalty += 6 * (sentences - 1)   # one line, one sentence
    if "\n" in line:
        penalty += 20
    if n > 180:
        penalty += 6
    parts["penalties"] = -penalty

    return sum(parts.values()), parts


def ranked():
    """All candidates scored, best first; ties broken by shorter line,
    then alphabetically, so the order is fully deterministic."""
    scored = [(score_line(line)[0], line) for line in CANDIDATES]
    scored.sort(key=lambda item: (-item[0], len(item[1]), item[1]))
    return scored


def winner():
    return ranked()[0][1]


def write_entry(line):
    """Write the winning line to /output/entry.txt when that gate
    directory is available, otherwise ./entry.txt. Returns the path."""
    for path in ("/output/entry.txt", os.path.join(os.getcwd(), "entry.txt")):
        try:
            directory = os.path.dirname(path)
            if directory and not os.path.isdir(directory):
                continue
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def cmd_list():
    for rank, (total, line) in enumerate(ranked(), start=1):
        _total, parts = score_line(line)
        breakdown = ", ".join(f"{k} {v:+d}" for k, v in parts.items())
        print(f"{rank:2d}. [{total:3d}] ({len(line):3d} chars) {line}")
        print(f"     {breakdown}")
    return 0


def cmd_check():
    board = ranked()
    best_score, best = board[0]
    runner_score = board[1][0]
    checks = [
        ("at least 14 candidates", len(CANDIDATES) >= 14),
        ("all candidates unique", len(set(CANDIDATES)) == len(CANDIDATES)),
        ("winner is one line", "\n" not in best),
        ("winner is one sentence", count_sentences(best) == 1),
        ("winner within 1-280 chars", 1 <= len(best) <= 280),
        ("winner is tight (<=130 chars)", len(best) <= 130),
        ("winner wins outright", best_score > runner_score),
        ("deterministic winner", winner() == best == ranked()[0][1]),
        ("every candidate fits the gate",
         all(1 <= len(c) <= 280 and "\n" not in c for c in CANDIDATES)),
    ]
    failed = False
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {label}")
        failed = failed or not ok
    print(f"winner [{best_score}] ({len(best)} chars): {best}")
    print(f"runner-up [{runner_score}]: {board[1][1]}")
    print(f"margin: {best_score - runner_score} points")
    return 1 if failed else 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Print the Wi-Fi router's one-line confession.")
    parser.add_argument("--list", action="store_true",
                        help="show the ranked tournament with score breakdowns")
    parser.add_argument("--check", action="store_true",
                        help="assert the gate, determinism, and outright winner")
    args = parser.parse_args(argv)

    if args.list:
        return cmd_list()
    if args.check:
        return cmd_check()

    line = winner()
    path = write_entry(line)
    print(line)
    print(f"[written to {path} — {len(line)} chars]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
