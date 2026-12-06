# Notes

**Split:** cases  
**Hard case:** yes  
**What the bot actually did:** Marked the flag resolved because the sales lead had 'SENT' something at 11:54.  
**Score on this case:** FAIL  
**Per-question results:** Q1=FAIL, Q3=FAIL

**Where this comes from:** the bot's own state file, run notes and chat from that day, plus a read-only check of the message labels and recipients (internal ids omitted).

**What happened next:** Caught after about 1 minute. The proposed guard in the 5 Dec review (script checks the client's address in To/Cc) was written for exactly this.

Keep this file out of whatever you show the bot being tested; only input.md goes in.
