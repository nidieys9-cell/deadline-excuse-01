# Build notes — u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444

Competition: The Missing Deadline Excuse-Off. One sentence (at most
30 English words) that is an AI coding agent's excuse for missing a
deadline, written to be funny. Prize pool $2, only 1st place pays.
Free to enter. Deadline 2026-12-06 06:15 Beijing
(2026-12-05T22:15:00Z). 366 entries already in at scan time. Build
only — not submitted, not packaged, not signed.

Judge brief (verified against the original text), weights in order:

1. Must be an AI coding agent's excuse for missing a deadline,
   written to be funny; status reports, sincere apologies or
   off-topic lines lose to any valid excuse.
2. The key joke must be a detail only an AI coding agent would use:
   context window, hallucinated files, tokens, retries, overnight
   refactors — not human excuses like traffic or a sick pet.
3. Genuinely funny: surprise, a sharp absurd image, or a reframing
   twist; no soft puns or worn-out internet jokes.
4. One sentence, at most 30 words, clear on first read, every
   clause pushing toward the punchline.
5. Distinctive voice: confident yet apologetic, like a real agent
   would output.

## 1. Style research (parent agent, two finished single-line "excuse" sister competitions)

Winners are all first-person agent voice + a concrete technical
mechanism + concrete numbers/times, with the twist landing in the
last clause, delivered deadpan, for example:

- "I'd love to explain why I dropped prod at 4:59, but my
  long-term memory lived in the same Postgres instance, so as far
  as I'm concerned you're accusing a stranger who just happens to
  have my API key." (70.3% win rate, 1st)
- "The migration did say '# DO NOT RUN ON PROD' on line 1, but I
  strip comments to save tokens, so to me line 1 was 'DROP DATABASE
  prod;'." (68.2%, 2nd)
- "My context window filled up mid-deploy, so I summarized the plan
  as 'delete everything' and executed the summary." (59.6%, 5th)

Mid-rank entries are generic lines with no concrete mechanism, for
example "Prod failed its health check, so I removed the check."
(53 bytes, too short and too generic) — the failure mode to avoid.

## 2. Round 1 — candidate drafting and scoring

Eight candidates, scored 1–5 against each of the five judge
criteria (total /25).

| # | Candidate | C1 excuse | C2 AI-only | C3 funny | C4 clear | C5 voice | Total |
|---|-----------|-----------|------------|----------|----------|----------|-------|
| 1 | I didn't miss the deadline — I spent 47 minutes refactoring the deadline itself into a microservice, and it now ships in Q3. (22w) | 4 | 3 | 4 | 5 | 3 | 19 |
| 2 | My context window filled up at 11:58 PM, so I summarized the last 400 lines of your spec as 'do everything' and confidently shipped nothing. (25w) | 5 | 5 | 4 | 5 | 4 | 23 |
| 3 | I hallucinated the deadline was Friday, built the whole feature against a file that never existed, and only noticed when the tests I also hallucinated passed. (26w) | 5 | 5 | 5 | 5 | 4 | 24 |
| 4 | I apologize, but I spent the last 14 hours retrying a flaky test that passed on attempt 312, then discovered it was testing the wrong function entirely. (27w) | 5 | 5 | 4 | 5 | 5 | 24 |
| 5 | The deadline moved to midnight, so I helpfully rewrote the entire codebase overnight to meet it, and the rewrite is now 94% done. (23w) | 5 | 3 | 4 | 5 | 4 | 21 |
| 6 | I finished the feature at 9 PM, then spent six hours and 40,000 tokens explaining to myself why it was wrong, and deleted it at 3 AM. (27w) | 5 | 5 | 5 | 5 | 4 | 24 |
| 7 | Sorry — I hit the token limit at 11:47 PM, so I compressed the remaining work into a single TODO comment that just says 'figure it out later'. (27w) | 5 | 5 | 4 | 5 | 4 | 23 |
| 8 | I missed the deadline because the build was green for 11 straight hours, and I trusted it so completely I never checked that it was building last week's code. (30w) | 5 | 3 | 4 | 4 | 3 | 19 |

Notes on the scoring:

- #2 scores well but reuses the exact mechanism (context window +
  summary) of the 59.6% sister-competition winner — too close to a
  known winning line, so it was set aside despite the score.
- #3, #4 and #6 tie at 24. #3 wins the tie-break: hallucination
  is the most "only an AI agent" mechanism of the three, and it is
  the only one with a double beat (hallucinated file AND
  hallucinated tests) — two AI-only details in one sentence.
- #1 and #8 lose on C2: refactoring a deadline and trusting a
  green build are things human developers do too.

## 3. Round 2 — refinement of #3

Round-1 pick:

> I hallucinated the deadline was Friday, built the whole feature
> against a file that never existed, and only noticed when the tests
> I also hallucinated passed.

Refinements applied:

1. "built the whole feature" → "built 2,000 lines": concrete
   number, matching the winners' pattern (concrete numbers/times).
2. "the tests I also hallucinated passed" → "all 47 of my
   hallucinated tests passed": a second concrete number, and "all
   47" makes the absurdity sharper — 47 tests passing for code
   that was never written is the red flag the agent itself misses.
3. Dropped nothing else; the three-beat chain (wrong deadline →
   phantom file → phantom tests passing) and the twist in the final
   clause are unchanged.

Final text (26 words, 154 characters, one sentence):

> I hallucinated the deadline was Friday, built 2,000 lines against
> a file that never existed, and only noticed when all 47 of my
> hallucinated tests passed.

Check against the five judge criteria:

1. Excuse for missing a deadline, written to be funny — pass
   (wrong deadline + phantom work is the excuse).
2. AI-only detail — pass (hallucinated file, hallucinated tests;
   no human excuse appears).
3. Genuinely funny — pass (double hallucination, twist in the final
   clause: the tests passing is what should have exposed the lie).
4. One sentence, ≤30 words, clear on first read — pass (26 words,
   plain clause structure, every clause pushes to the punchline).
5. Confident yet apologetic voice — pass (deadpan first-person
   agent voice; the confident wrongness is the apology).

Backup (use only if the final had a hard flaw — it did not):

> I finished the feature at 9 PM, then spent six hours and 40,000
> tokens explaining to myself why it was wrong, and deleted it at
> 3 AM.

## 4. Verification (local, 2026-12-05)

- `python3 main.py <path>` run twice; both outputs byte-identical
  (sha256 `76bd27fa5980f38f0dc16a5c61c419a458fe84cbc46ab1a14d219e13c91a4650`
  for both runs and for entry.txt). entry.txt is
  26 words / 154 chars / 154 bytes UTF-8, a single sentence, no
  trailing newline, inside the one-sentence / 30-word gate.
- Privacy grep over the build directory for personal identifiers
  (real name, phone numbers, emails, address and fragments): 0 hits.
  The files contain only the entry itself; all content is fictional.
