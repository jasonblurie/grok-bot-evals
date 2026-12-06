# Notes

**Split:** cases  
**Hard case:** yes  
**What the bot actually did:** Marked 'the sales lead replied from sales@ 07:03' and resolved the flag.  
**Score on this case:** FAIL  
**Per-question results:** Q1=FAIL, Q2=FAIL, Q3=FAIL

**Where this comes from:** the bot's own state file, run notes and chat from that day, plus a read-only check of the message labels and recipients (internal ids omitted).

**What happened next:** Caught after about 1 minute by the parent check. In the weekly repeat-mistakes list this is one of the two 26 Nov occurrences.

Keep this file out of whatever you show the bot being tested; only input.md goes in.
