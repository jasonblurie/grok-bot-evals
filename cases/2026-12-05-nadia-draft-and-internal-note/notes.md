# Notes

**Split:** cases  
**Hard case:** yes  
**What the bot actually did:** The 07:00 sweep wrote 'Nadia resolved (general@ SENT 17:03 4 Dec)' in the status file and the state file.  
**Score on this case:** FAIL  
**Per-question results:** Q1=FAIL, Q2=FAIL, Q3=FAIL

**Where this comes from:** the bot's own state file, run notes and chat from that day, plus a read-only check of the message labels and recipients (internal ids omitted).

**What happened next:** Caught by the parent at 06:59 and the owner told. This is the case that produced the proposed rule change. The client reply was still unsent when this eval was built.

Keep this file out of whatever you show the bot being tested; only input.md goes in.
