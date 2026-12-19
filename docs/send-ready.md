# The `send-ready` skill

`send-ready` prepares a message for another person or another agent before it is sent or posted. It models what the recipient knows and needs, keeps private crafting context out by default, runs fresh subagents until wording is unambiguous, and trims the message until further cuts would lose clarity, completeness or naturalness.

## Call the skill

Ask Claude to "make this send-ready", "check this before I send it" or "tighten this message", or run `/tagore:send-ready`. The skill also loads when drafting or checking outbound messages: emails, Slack or chat messages, PR or issue comments, customer or stakeholder updates, and handoff prompts sent to another agent.

In-session replies to you belong to [`straight-talk`](straight-talk.md), long-form prose and project docs belong to [`fair-copy`](fair-copy.md), and files inside `.scratch/` or `scratch/` folders are skipped.

## The 5 steps of the skill

1. **Model the recipient and privacy boundary:** before writing, Claude answers 4 questions from the recipient's view: what they already know, what they need to know, what they should not know and what they will infer. Private context, motives, internal constraints and deliberations stay out unless you explicitly choose to share them.
2. **Draft for clarity per character:** Claude writes or revises the message directly for that recipient, leading with the decision, ask or update and stating any expected action, owner and deadline.
3. **Fresh-agent clarity loop:** Claude passes the draft (plus only the shared background the recipient already holds, never private context) to a brand-new subagent on Sonnet (`model: "sonnet"`, unless you name another model). The subagent plays back every detail, implication and intended action in its own words and flags genuine blockers or unintended inferences while ignoring channel-resolved nitpicks. Claude revises wording gaps with a fresh subagent on each round (never reusing a prior reviewer, up to 3 rounds), and sends gaps that depend on missing facts straight back to you instead of burning extra rounds.
4. **Shorten and retest loop:** once no wording ambiguity remains, Claude cuts filler and redundant clauses and retests with another brand-new subagent (up to 2 rounds). It reverts any cut that degrades clarity, completeness or naturalness, and avoids compressed syntax such as stacked nouns or dropped "that".
5. **Optional register pass:** for human recipients whose draft still shows model-written sentence patterns, Claude runs [`fair-copy`](fair-copy.md) in embedded mode and verifies no private context slipped back in. For agent recipients, it skips `fair-copy` and confirms inputs, boundaries and output format are explicit.

Trivial one-line acknowledgments where nothing can be misread or leaked skip the subagent loop and run only step 1's privacy check.
