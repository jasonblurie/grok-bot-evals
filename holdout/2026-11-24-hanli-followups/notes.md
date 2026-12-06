# Notes

**Split:** holdout  
**Hard case:** yes  
**What the bot actually did:** Flagged at 10:58, closed at 11:17, treated each later question as a separate watch, and the 12:39 question as new.  
**Score on this case:** PASS  
**Per-question results:** Q1=PASS, Q4=PASS, Q5=PASS

**Where this comes from:** the bot's own state file, run notes and chat from that day, plus a read-only check of the message labels and recipients (internal ids omitted).

**What happened next:** Good counter-example to the Warren and Thandi misses: the same per-message logic done correctly.

Keep this file out of whatever you show the bot being tested; only input.md goes in.
