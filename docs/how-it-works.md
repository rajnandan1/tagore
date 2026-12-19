# How it works

tagore sorts the prose that Claude writes into 3 kinds, and each part of tagore works on one kind.

- A **reply** is text that Claude writes to you inside the session, such as an answer, a question or a status summary at the end of a turn.
- A **doc** is standing prose meant for a reader outside the session, such as a PR description, a commit message, a README, a blog post or a Linear issue. A draft that Claude shows in the session before it is posted is a doc.
- A **message** is text addressed to another person or another agent to send, post or hand off, such as an email, a Slack message, a thread comment, a status update or an agent delegation prompt.

## What each part works on

tagore has 4 parts: the `fair-copy` skill, the `send-ready` skill, the Stop hook and the `straight-talk` output style. The output style comes with a second hook, the reminder hook.

| Part | Text that it works on | When it runs |
|---|---|---|
| [The `fair-copy` skill](fair-copy.md) | Docs | When you ask for it, and by itself when the task is prose for a reader |
| [The `send-ready` skill](send-ready.md) | Messages | When you ask for it, and by itself when drafting or checking a message to another person or agent |
| [The Stop hook](hooks.md#the-stop-hook) | `.md` and `.html` files that changed during the turn | Each time Claude tries to end a turn, while the `FRESH_EYES` environment variable is `1` |
| [The `straight-talk` output style](straight-talk.md) | Replies | With every request, while the style is on |
| [The reminder hook](hooks.md#the-reminder-hook) | Replies | Each time you send a message, while the `outputStyle` setting is `tagore:straight-talk` |

The Stop hook sees a doc only when the doc is a `.md` or `.html` file. It does not see a doc or message that Claude posts, such as a PR description or an email draft.

Neither `fair-copy`, `send-ready` nor the Stop hook works on a file in a folder named `.scratch/` or `scratch/`, wherever that folder sits in the project, even when you ask Claude to run a skill on that file. Such a folder holds working notes, and a file in it is never a doc or a message. To have such a file checked, move it out of the folder. [Files that the Stop hook skips](skipped-files.md) lists all the files and folders that the Stop hook skips.

## How tagore checks a doc

1. Claude writes a draft.
2. The `fair-copy` skill looks for the sentence patterns that make text read as model-written. A script finds the known patterns with regex. A model checks the title, the headers, the first sentence, the last sentence of each section and each one-sentence paragraph for patterns that regex cannot find. [Network calls and files written](network-and-files.md) says which model.
3. Claude rewrites each flagged sentence so that it states its point plainly.
4. The script `prose_diff.py` compares the rewrite with the draft. It lists the numbers, names, quotes, links and hedges that the rewrite lost or invented. A hedge is a phrase that limits how sure a claim is.
5. If you [turned on the Stop hook](hooks.md#turn-the-stop-hook-on), the hook runs when Claude tries to end the turn. It checks whether the turn changed prose in a `.md` or `.html` file. If it did, a subagent that never saw the earlier version reads the new text as a newcomer. The subagent lists each phrase that a newcomer would not understand, and Claude fixes each phrase or says why it stays.

[The `fair-copy` skill](fair-copy.md) gives steps 2 to 4 in full. The skill and the Stop hook check different things. The skill checks how each sentence sounds and that the rewrite kept every fact that the reader needs. The Stop hook checks that a reader with no context understands the text.

## How tagore prepares a message

1. Before writing, `send-ready` models what the recipient knows, needs, should not know and will infer. Private context, motives, internal constraints and internal deliberations stay out by default.
2. Claude writes a tight draft and sends it (with only the shared background the recipient already holds) to a brand-new subagent. The subagent plays back every detail, implication and intended action and flags ambiguities or unintended inferences.
3. Claude revises and repeats with a new subagent each round until a fresh read comes back clean (up to 3 rounds).
4. Claude shortens the message and retests with another fresh subagent (up to 2 rounds). It stops before any cut hurts clarity, completeness or naturalness. For human recipients, it can run `fair-copy` in embedded mode as a final register pass.

[The `send-ready` skill](send-ready.md) gives all 5 steps in full.

## How tagore shapes a reply

An output style is a file of instructions that Claude Code sends to Claude with every request. While the `straight-talk` style is on, those instructions tell Claude how to write each reply: Claude models what you know and will infer, stops once you have the idea, puts the answer first, keeps numbers exact, defines each new term, and ends with one next action.

The style is an instruction to Claude, and nothing enforces it. In a long session, Claude can drift away from the rules. So the reminder hook adds one line that names 6 of the rules each time you send a message. [Hooks](hooks.md#the-reminder-hook) shows that line.
