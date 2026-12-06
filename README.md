# grok-bot-evals

A small, real-world eval for a Grok Bot routine, and a method you can copy: **test a bot against real past cases, grade it with a pass/fail grader, hold some cases back, and change one thing at a time.**

The example here is a "booking-flag" watcher for a South African wine-tour company. Every sweep, the bot decides which booking enquiries in the mailboxes are still unanswered, flags them, and closes a flag only when the client has really been answered. It kept getting the tricky cases wrong, so we turned each miss into a test case.

All client, staff and company details in this repo are anonymised (pseudonyms such as Anke or Dawid, role mailboxes such as `sales@` and `ops@`). The timing facts the cases depend on are kept.

## Results

| Run | Change | `cases/` (20) | `holdout/` (5) | All 25 |
|---|---|---|---|---|
| 5 Dec 2026 (baseline) | none: what the bot actually did | 10/20 (50%) | 3/5 (60%) | **13/25 (52%)** |
| 6 Dec 2026 | one new "answered" rule in the prompt (+2 small companion fixes) | **20/20 (100%)** | **5/5 (100%)** | **25/25 (100%)** |

The set is built from the bot's known misses on purpose, so 52% is not its overall accuracy. It shows the bot is fine on easy "client wrote, we replied in minutes" cases and weak on the tricky ones (drafts, internal notes, new messages on closed threads).

Per question, passes when the question applied:

| Question | 5 Dec | 6 Dec |
|---|---|---|
| Q1 closed only on a send to the client's own address | 9/16 | 16/16 |
| Q2 drafts not counted | 4/8 | 8/8 |
| Q3 internal notes not counted | 4/7 | 7/7 |
| Q4 reply newer than the client's latest message; new message starts a new flag | 2/5 | 5/5 |
| Q5 flagged on time, not missed | 7/10 | 10/10 |
| Q6 only a real unanswered request, full message read | 5/6 | 6/6 |

Details: [`results/2026-12-05.md`](results/2026-12-05.md) and [`results/2026-12-06.md`](results/2026-12-06.md). Raw answers from the 6 Dec run are in [`runs/2026-12-06-answered-rule/`](runs/2026-12-06-answered-rule/).

**Caveat.** The 6 Dec answers were produced in one session from `input.md` only, not in 25 fully isolated chats. Read the 25/25 as "the new prompt gets these cases right", not as a live accuracy figure. The cases are summaries, so they test the decision, not whether the bot opens the right message.

## The method

1. **Real cases.** Each case is something that actually happened: what the bot could see at that moment (`input.md`), the right decision and why (`expected.md`), and what the bot really did (`notes.md`). No invented scenarios.
2. **A pass/fail grader.** [`grader.md`](grader.md) has six yes/no questions, each tied to a real failure. "If unsure, FAIL." A case passes only if every question that applies is PASS.
3. **Held-back cases.** Five cases live in `holdout/`. You never tune the prompt against them, so they tell you whether a fix generalises or just memorises the cases you looked at.
4. **One change at a time.** Change one thing (here, one rule), rerun everything, compare with the previous score. Keep the change only if `cases/` reaches 90% or better and `holdout/` does not drop.

## How to test a Grok Bot routine before trusting it

1. Collect real failures (and a few easy successes and hard negatives) from the routine's own logs. Add them as cases the same day, while the facts are still available.
2. Write the grader questions from the failures. Add a question for each new kind of mistake instead of stretching an old one.
3. Run the unchanged routine prompt first to get a baseline. Do not skip this: it tells you whether a change helped.
4. Make one change to the prompt (or the rules block the bot reads). Rerun.
5. Compare `cases/` and `holdout/`. Keep the change if the score goes up and the holdout does not drop. Otherwise undo it.
6. Only then let the routine run unattended, and keep adding cases whenever it gets one wrong.

## How to run it

```
cases/<date>-<name>/     20 working cases
  input.md                 what the bot is shown
  expected.md              the right decision and why (never show this to the bot)
  notes.md                 what the bot actually did and what happened next
holdout/<date>-<name>/   5 held-back cases, same three files
grader.md                the six PASS/FAIL questions
run-prompt.md            the text to give the bot, followed by ONE input.md
results/<date>.md|.csv   write-up and one row per case, one column per question
runs/<date>-<label>/     raw answers from a rerun
score.py                 turns a results CSV into pass rates
_template/               blank input / expected / notes for a new case
```

1. Edit the rules block in `run-prompt.md` to the version you want to test.
2. For each folder in `cases/`, give the bot `run-prompt.md` followed by that folder's `input.md` only. Use a fresh chat each time so it cannot learn from earlier cases. Save its answer in `runs/<date>-<label>/<case>.md`.
3. Grade each answer with `grader.md` against that case's `expected.md`. A second bot or a person can do it. Record PASS, FAIL or n/a per question; where unsure, FAIL.
4. Put the grades in `results/<date>.csv` (columns `split,case,Q1..Q6,result`) and run:

   ```
   python3 score.py results/2026-12-06.csv
   ```

   Expected output for the 6 Dec results:

   ```
   cases: 20/20 = 100%
   holdout: 5/5 = 100%
   all: 25/25 = 100%
   Q1: 16/16 pass
   Q2: 8/8 pass
   Q3: 7/7 pass
   Q4: 5/5 pass
   Q5: 10/10 pass
   Q6: 6/6 pass
   ```

   `python3 score.py results/2026-12-05.csv` reproduces the baseline: `all: 13/25 = 52%`.
5. Only after a change looks good on `cases/`, run `holdout/` the same way. Never change the prompt to fix a holdout case; if you must, move that case into `cases/` and write a new holdout case.

## Adding a case

Copy `_template/` to `cases/<date>-<name>-<what-went-wrong>/` and fill in the three files. In `input.md` list what was visible at that moment, one line per message with the time, mailbox, label (SENT or DRAFT) and who it was addressed to, without hinting at the answer. Do not put real addresses, phone numbers, names or amounts in a case. Every fifth new case goes to `holdout/`.

## Known limits

- A passing case means the answer matched what was right at the time, using only the facts in `input.md`.
- Cases are summaries, not live mailboxes, so the eval cannot check that the bot opens the right message.
- Website forms and chat apps are not covered.
- Whether replies to the company's own partner-outreach emails count as booking requests was left open and is not scored.

## Licence

MIT. See [`LICENSE`](LICENSE).
