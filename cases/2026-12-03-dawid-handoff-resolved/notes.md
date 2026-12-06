# Notes

**Split:** cases  
**Hard case:** yes  
**What the bot actually did:** The handoff treated both as resolved. Parent re-check found Dawid still open and the drafting bot was asked to draft his reply.  
**Score on this case:** FAIL  
**Per-question results:** Q1=FAIL

**Where this comes from:** the bot's own state file, run notes and chat from that day, plus a read-only check of the message labels and recipients (internal ids omitted).

**What happened next:** Caught by the parent at 10:57; the owner told the correction. Dawid got his first reply at 14:22.

Keep this file out of whatever you show the bot being tested; only input.md goes in.
