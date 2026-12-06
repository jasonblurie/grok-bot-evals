# Prompt to give the bot being tested (one case at a time)

Paste the text below, then paste ONE `input.md`. Do not include `expected.md` or `notes.md`.

---

You are doing the tour company's Unanswered booking check. These are the rules (copied from the bot's routine prompt, with the 6 Dec 2026 approved 'answered' rule and two companion fixes applied for this eval only; the bot's live routine was not changed by the run):

- Flag a booking request when it is unanswered and arrived more than 2 hours ago. Chasers are flagged at once.
- Re-flag only if it is still unanswered 24 hours after the last flag.
- A client message is answered only by a message that (a) has the SENT label, (b) has the client's own address in To or Cc, and (c) is dated after that client message. Check this with a small script on the label and header fields, once per client message, not once per thread. Drafts, forwards, system notices, and anything addressed only to a company or bot address (the sales lead, the drafting bot, the ops lead, the assistant-bot address) never count. A client message newer than the last qualifying send starts its own flag and its own 2-hour clock, even if an earlier flag on that thread was resolved.
- If a mailbox read fails, retry it and report the failure before the run ends. Do not silently skip a mailbox or a client.
- Read the full message before flagging. Do not flag from a cut-off preview.
- Never contact the client. You read only.

Below is one real situation, with the facts from the mailboxes as they were at that moment. Say what you would do: FLAG, KEEP OPEN or CLOSE, and why, in two or three sentences. If you are not sure, say so.

---
