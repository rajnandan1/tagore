# The `send-ready` skill

The `send-ready` skill prepares a message for another person or another agent before it is sent or posted. It models what the recipient knows and needs, keeps private crafting context out by default, tests the draft with a fresh subagent on each round, and trims the message until further cuts would hurt clarity, completeness or naturalness.

## Call the skill

Say "make this send-ready", "check this before I send it" or "tighten this message", or run `/tagore:send-ready`. The skill also loads when you ask Claude to draft or check an outbound message: an email, a Slack or chat message, a PR or issue comment, a customer or stakeholder update, or a handoff prompt to another agent.

It does not cover Claude's own replies to you in the session (use [`straight-talk`](straight-talk.md)), standing docs or long-form prose such as READMEs and essays (use [`fair-copy`](fair-copy.md)), or files in a `.scratch/` or `scratch/` folder.

## The 5 steps of the skill

The skill follows this order:

1. **Model the recipient and set the privacy boundary.** Before drafting, Claude answers 4 questions from the recipient's perspective: what they already know, what they need to know, what they should not know and what they will infer. Private context, motives, internal constraints and internal deliberations stay out by default unless you ask to include them.
2. **Draft for clarity per character.** Claude writes or revises the message directly for that recipient, leading with the decision, ask or update and naming any expected action, owner and deadline.
3. **Fresh-agent clarity loop.** Claude sends the draft (plus only the shared background the recipient already holds, never private context) to a brand-new subagent on Sonnet (`model: "sonnet"`, unless you named another model). The subagent plays back every detail, implication and intended action in its own words and lists any gaps, ambiguities or unintended inferences. If anything is missed or misread, Claude revises the draft and spawns a new subagent for the next round, up to 3 rounds. It never reuses a subagent that saw an earlier draft.
4. **Shorten and retest loop.** Once the clarity loop passes, Claude cuts filler and redundant clauses and tests the shorter message with another fresh subagent, up to 2 rounds. It reverts any cut that loses clarity, completeness or naturalness, and avoids compressed syntax such as stacked nouns or dropped "that".
5. **Optional register pass.** If the recipient is a person and the message still shows model-written sentence patterns, Claude runs [`fair-copy`](fair-copy.md) in embedded mode and checks that no private context slipped back in. If the recipient is another agent, Claude skips `fair-copy` and checks that inputs, boundaries and the expected output format are explicit.

For a trivial one-line acknowledgment where nothing can be misread or leaked, Claude skips the subagent loop and runs only the privacy check in step 1.
