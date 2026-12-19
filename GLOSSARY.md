# tagore

tagore is a Claude Code plugin that shapes the prose Claude writes, so that the reader understands it on one read.

## Language

**Reply**:
Text that Claude writes to the user inside the session, such as an answer, a question or a status summary at the end of a turn.
_Avoid_: response, chat message, output

**Doc**:
Prose meant for a reader outside the session, whether Claude or the user saves or posts it, such as a PR description, a commit message, a README, a blog post or a Linear issue. A draft that Claude shows in the session before it is posted is a doc. A file in a `.scratch/` or `scratch/` folder holds working notes and is never a doc.
_Avoid_: deliverable, document

**Message**:
Text addressed to another person or another agent to send, post or hand off, such as an email, a Slack message, a thread comment, a status update or an agent delegation prompt.
_Avoid_: response, output

**Thread comment**:
A comment posted in a PR review, an issue or a chat thread outside the session. It is a message.
_Avoid_: reply
