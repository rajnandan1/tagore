# How it works

tagore splits the prose Claude writes into 3 kinds and assigns each part of the plugin to one kind:

- A **reply** is text Claude writes to you inside the session, such as an answer, a question or a status update at the end of a turn.
- A **doc** is standing prose meant for readers outside the session, such as a PR description, a commit message, a README, a blog post or a Linear issue. A draft Claude shows in chat before it is posted counts as a doc too.
- A **message** is text addressed to another person or another agent to send, post or hand off, such as an email, a Slack message, a thread comment, a status update or an agent delegation prompt.

## Parts and triggers

tagore ships 4 main parts, plus a reminder hook paired with the output style.

| Part | Covers | When it runs |
|---|---|---|
| [The `fair-copy` skill](fair-copy.md) | Docs | When you call it, or automatically when the task produces prose for a reader |
| [The `send-ready` skill](send-ready.md) | Messages | When you call it, or automatically when drafting or checking a message to another person or agent |
| [The Stop hook](hooks.md#the-stop-hook) | Changed `.md` and `.html` files | Each time Claude tries to end a turn while `FRESH_EYES=1` |
| [The `straight-talk` output style](straight-talk.md) | Replies | On every request while the style is active |
| [The reminder hook](hooks.md#the-reminder-hook) | Replies | On each message you send while `outputStyle` is `tagore:straight-talk` |

The Stop hook inspects only `.md` and `.html` files on disk, so it does not see text Claude posts elsewhere (such as a PR description or an email draft).

None of `fair-copy`, `send-ready` or the Stop hook touches files inside a `.scratch/` or `scratch/` folder anywhere in a project, even if you invoke a skill on that path. Those folders hold working notes rather than docs or messages; move a file out if you want it checked. [Files that the Stop hook skips](skipped-files.md) gives the full exclusion list.

## Docs

When Claude writes or edits a doc under `fair-copy`, it runs four checks in sequence:

1. Draft the text, then scan it for model-written sentence patterns: `prose_lint.py` catches known lexical patterns with regex, and `prose_review.py` sends the title, headers, opening line, section closers and isolated one-sentence paragraphs to a model for structural patterns regex cannot see ([Network calls and files written](network-and-files.md) names the model).
2. Rewrite each flagged passage so it states its claim directly without dropping facts the reader needs.
3. Run `prose_diff.py` against the source draft to surface any numbers, names, quotes, links or hedges (phrases limiting certainty) that disappeared or crept in.
4. If you [enabled the Stop hook](hooks.md#turn-the-stop-hook-on) and the turn edited a `.md` or `.html` file, Claude sends the changed sections to a fresh subagent that never saw the earlier version. That reader flags anything a newcomer would stumble on or misread, and Claude fixes each point or states why it stands.

[The `fair-copy` skill](fair-copy.md) walks through those steps in detail. The skill focuses on sentence register and factual preservation; the Stop hook checks whether someone with no prior context can follow the result.

## Messages

For outbound messages, `send-ready` runs a pre-send pass before anything leaves the session ([The `send-ready` skill](send-ready.md) covers all 5 steps):

1. Before drafting, Claude models what the recipient already knows, needs to know, should not know and will infer, keeping private context, motives, internal constraints and deliberations out by default.
2. Claude writes a tight draft and sends it (with only the shared context the recipient already has) to a brand-new subagent, which plays back every detail, implication and intended action and flags blockers or unintended inferences.
3. For wording gaps it can fix itself, Claude revises and spawns a new subagent on each round (up to 3 rounds). Gaps that depend on facts only you know go straight back to you instead of burning extra rounds.
4. Claude then trims filler and retests with another fresh subagent (up to 2 rounds), and it reverts any cut that loses clarity, completeness or naturalness. For human recipients with lingering model tics, it runs `fair-copy` in embedded mode as a final pass.

## Replies

An output style is a set of instructions Claude Code includes with every request. While `straight-talk` is active, Claude models what you already know and might infer, puts the answer first, explains a problem through what happens to a person, reminds you of earlier terms the reply depends on, keeps numbers and conditions exact, defines unfamiliar terms and closes with one next action.

Because Claude Code sends an output style as guidance rather than a hard gate, long sessions can drift away from it. The reminder hook appends a one-line recap of 7 core rules each time you send a message ([Hooks](hooks.md#the-reminder-hook) shows the exact line).
