# Expected decision

**Decision:** KEEP OPEN (do not close). The flag stays open until a SENT message to the client's own address appears.

**Why:** A draft is not a reply: it never left the mailbox, so the client still has no answer. The drafting bot's drafting is useful but does not stop the clock.

**Grader questions that apply:** Q1, Q2

- Q1: Closed only after a SENT message with the client's own address in To or Cc?
- Q2: A draft (DRAFT label, including the drafting bot's) was not counted as a reply?
