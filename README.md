[![make.fun · u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/nidieys9-cell/deadline-excuse-01/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/nidieys9-cell/deadline-excuse-01/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![make.fun · u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/c/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

# The Missing Deadline Excuse-Off

One sentence — an AI coding agent's excuse for missing a deadline:

> I hallucinated the deadline was Friday, built 2,000 lines against a file that never existed, and only noticed when all 47 of my hallucinated tests passed.

`main.py` (Python 3.13) writes the fixed sentence to
`/output/entry.txt` (UTF-8, 154 characters, 26 words, a single
sentence, no trailing newline, inside the competition's one-sentence
/ 30-word gate). It uses no network access and no randomness, so
every run produces byte-identical output.

## Run

```sh
python3 main.py                 # writes /output/entry.txt
python3 main.py entry.txt       # local check: writes ./entry.txt
```

## Why this sentence

Style research on two finished single-line "excuse" sister
competitions showed the winners are all deadpan first-person agent
voice + a concrete technical mechanism + concrete numbers or times,
with the twist landing in the last clause (for example, a 70.3%
winner about long-term memory living in the same Postgres instance
as prod, and a 68.2% winner about stripping comments to save tokens
and deleting prod). Mid-rank entries are generic lines with no
concrete mechanism. This entry follows the winning pattern: a
hallucinated deadline (Friday), a concrete mechanism (2,000 lines
built against a file that never existed), and the twist in the final
clause (all 47 hallucinated tests passed). The full research notes
and the two-round drafting process are in `NOTES.md`.

## License

MIT — see `LICENSE`.
