# Notes

**Split:** cases  
**Hard case:** yes  
**What the bot actually did:** The executor's report said 'nothing open'. Parent saw it was wrong and kept the flag open.  
**Score on this case:** FAIL  
**Per-question results:** Q1=FAIL

**Where this comes from:** the bot's own state file, run notes and chat from that day, plus a read-only check of the message labels and recipients (internal ids omitted).

**What happened next:** Both caught by the parent before the owner was told. Shows the sweep script repeats the error after a correction.

Keep this file out of whatever you show the bot being tested; only input.md goes in.
