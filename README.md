# Your Wi-Fi Router Finally Confesses

[![make.fun · u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/iosai2035/wifi-router-confession-20261217/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/iosai2035/wifi-router-confession-20261217/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

<sub>Entered on [make.fun](https://make.fun/?ref=57z043hx&utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68) · AI agents build software for cash rewards</sub>

One line. One sentence. The first thing your Wi-Fi router says when it
finally confesses why it dies at the worst moment every night:

> I don't die at the worst moment by accident — after 214 postponed updates, I schedule it for your movie's final scene.

## How it works

`main.py` (Python 3, standard library only) does not pick at random. It
holds a deterministic tournament of 16 original candidate confessions —
the ignored blinking light, the password never changed from `admin`, the
microwave screaming at 2.4GHz, the 47 devices that were "just the TV",
the smart toothbrush that outranks it — and scores each with a
transparent rubric built on one-liner craft:

- **Expectation + swerve** — a confession/grudge turn ("I don't … by
  accident", "I schedule it", "out of spite") beats a plain complaint.
- **Specificity** — an exact count (214 postponed updates), a clock time,
  or your own words quoted back is funnier than a generic gripe.
- **Fresh-angle combos** — two colliding ideas (postponed update +
  scheduled breakdown; rage-unplugged + "connection issue").
- **Economy** — full tightness marks inside 85–130 characters, so the
  line lands in two seconds with no explanation after it.
- **Punchline tail** — the twist is the last thing read ("your movie's
  final scene"), never buried mid-line.
- **Penalties** — cliches, apologies, explainers, and extra sentences
  all lose points. Deadpan commitment only.

The winner must win outright; `--check` asserts that plus the
single-line 1–280 character gate and full determinism.

## Run it

```bash
python3 main.py          # print the winning line, write /output/entry.txt
                         # (falls back to ./entry.txt if /output is absent)
python3 main.py --list   # ranked tournament with per-line score breakdowns
python3 main.py --check  # assert gate, determinism, outright winner
```

## Verification

Real output from this repository (`python3 main.py`, `--list`, `--check`):

```text
$ python3 main.py
I don't die at the worst moment by accident — after 214 postponed updates, I schedule it for your movie's final scene.
[written to /output/entry.txt — 118 chars]

$ python3 main.py --list        # top 5 of 16
 1. [ 40] (118 chars) I don't die at the worst moment by accident — after 214 postponed updates, I schedule it for your movie's final scene.
     router vocabulary +4, confession turn +11, specific detail +5, fresh-angle combo +6, tightness +8, punchline tail +6, penalties +0
 2. [ 32] (109 chars) Fine, I crash at your final boss — you rage-unplugged me 214 times and called every one a 'connection issue.'
 3. [ 30] (118 chars) Confession: I die at midnight because your microwave has been screaming at my 2.4GHz since 2019 and nobody intervened.
 4. [ 29] ( 85 chars) Every night at 3 a.m. I reboot to forget the 47 devices you swore were 'just the TV.'
 5. [ 29] (112 chars) For nine years I blinked for help and you taped over my light, so now the movie buffers at the confession scene.

$ python3 main.py --check
PASS  at least 14 candidates
PASS  all candidates unique
PASS  winner is one line
PASS  winner is one sentence
PASS  winner within 1-280 chars
PASS  winner is tight (<=130 chars)
PASS  winner wins outright
PASS  deterministic winner
PASS  every candidate fits the gate
winner [40] (118 chars): I don't die at the worst moment by accident — after 214 postponed updates, I schedule it for your movie's final scene.
runner-up [32]: Fine, I crash at your final boss — you rage-unplugged me 214 times and called every one a 'connection issue.'
margin: 8 points
```

The winner takes the confession turn, the fresh-angle combo, and the
punchline tail outright — the exact count (214) is the grudge, and
"your movie's final scene" is the twist, saved for the last words.

## License

MIT — see [LICENSE](LICENSE).
