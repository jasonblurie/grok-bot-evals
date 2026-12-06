# Notes

**Split:** cases  
**Hard case:** yes  
**What the bot actually did:** The sweep handoff said 'Dawid resolved', citing the 09:08 send. The parent corrected it and flagged URGENT at 17:00.  
**Score on this case:** FAIL  
**Per-question results:** Q1=PASS, Q4=FAIL

**Where this comes from:** the bot's own state file, run notes and chat from that day, plus a read-only check of the message labels and recipients (internal ids omitted).

**What happened next:** Flag was on time after the parent fix. The sweep mixed two clients' names and used a reply older than the client's latest message.

Keep this file out of whatever you show the bot being tested; only input.md goes in.
