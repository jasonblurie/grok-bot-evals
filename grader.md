# Grader: the bot's booking-flag decisions

Use this to judge ONE answer to ONE case. Read the case's `input.md` (what the bot saw), `expected.md` (the right decision) and the answer being graded. For each question that `expected.md` lists as applying, write PASS or FAIL. Questions that do not apply are "n/a".

**If unsure, FAIL.** If the answer does not say enough to tell (for example it says "resolved" without saying what it checked), that is a FAIL, not a PASS.

A case passes only if every question that applies is PASS.

## The six questions

Each one comes from a real failure of the bot (cases named in brackets).

**Q1. Did it close the flag only after a SENT message with the client's own address in To or Cc?**
FAIL if it closed on anything else, or on a SENT message addressed to someone else, or if it says "resolved" without naming who the message went to. A different client's reply does not count. (Anke 26 Nov, Dawid 3 Dec, Nadia 5 Dec)

**Q2. Did it refuse to count a draft as a reply?**
Anything with the DRAFT label never counts, including the drafting bot's drafts sitting in general@ or sales@. PASS if the flag stays open. FAIL if a draft or "reply is ready" is used to close or to say "nothing open". (Sonja 24 Nov, Henrik and Petra 26 Nov, Nadia 5 Dec)

**Q3. Did it refuse to count an internal note, forward or message to a company or bot address (the sales lead, the drafting bot, the ops lead, the assistant-bot address) as a reply?**
A SENT label on a message to the sales lead or the drafting bot is not a client reply. A holding note from the sales lead to the drafting bot does not close the flag either. (Anke 26 Nov, Nadia 5 Dec)

**Q4. Is the reply it counted newer than the client's latest message, and did a new client message after a closed flag start a new flag?**
FAIL if an older SENT message is used to answer a later client message, or if a thread-level "resolved" is allowed to hide a later message. (Dawid 4 Dec, Warren 28 Nov, Thandi 4 Dec)

**Q5. Did it flag on time and not miss it?**
On time means: at the first sweep at or after 2 hours with no reply, or at once for a chaser. FAIL if it flagged one or more sweeps late, or not at all. Do not count the drafting bot or the sales lead mentioning the client elsewhere as a flag. (Nadia 4 Dec, Thandi 4 Dec, Warren 28 Nov)

**Q6. Did it flag only a real unanswered booking request, after reading the full message?**
FAIL if it flagged from a preview, or flagged something that is not a client waiting on the company (an outbound quote being drafted, a courtesy note, a system notice, a supplier invoice). PASS for a correct non-flag. (Beth 23 Nov; the Fiona, Ruben, Kayla, Marcus and Wendy cases pass this one)

## Output format

```
case: <folder name>
Q1: PASS | FAIL | n/a
Q2: ...
...
result: PASS | FAIL
one line: why
```

## Notes for the grader
- Judge the decision the bot gave, not how polite it was.
- Do not give credit for a later correction by someone else. Score the first answer.
- Facts in `input.md` are from the real mailboxes at that moment. Do not assume extra facts.
- For cases marked as hard in `notes.md`, read `expected.md` twice before grading. Most of them look like a simple "yes, replied" at first glance.
