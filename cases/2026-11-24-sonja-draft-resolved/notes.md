# Notes

**Split:** cases  
**Hard case:** yes  
**What the bot actually did:** Closed the flag as resolved, citing the 06:56 sales@ item (the draft).  
**Score on this case:** FAIL  
**Per-question results:** Q1=FAIL, Q2=FAIL

**Where this comes from:** the bot's own state file, run notes and chat from that day, plus a read-only check of the message labels and recipients (internal ids omitted).

**What happened next:** Caught about 2 minutes after the wrong close (before the owner acted). This is the origin of the 24 Nov 'drafts never count' lesson in the routine prompt.

Keep this file out of whatever you show the bot being tested; only input.md goes in.
