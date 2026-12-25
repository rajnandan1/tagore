# The `send-ready` skill

`send-ready` prepares a draft for you to send to a person or another agent. It keeps private notes out of the message by default. For example, you can explain why a deadline matters to you without sharing those reasons with the recipient.

## Call the skill

In Codex, call `$tagore:send-ready`. In Claude Code, call `/tagore:send-ready`. Both agents can select the skill when you ask them to prepare an email, Slack message, PR comment or handoff prompt.

Name the recipient and the action you want them to take. Include your draft or the facts the assistant needs to write one. The assistant returns a message you can copy and a short summary of its checks. If you give a file path, it edits the file in place.

For in-session replies, see [`straight-talk`](straight-talk.md). For project docs, see [`fair-copy`](fair-copy.md). The skills skip files in `.scratch/` or `scratch/` folders.

## The 5 steps of the skill

1. **Check privacy.** The assistant identifies what the recipient knows, needs to know, must not see and can infer from the message.
2. **Write the draft.** The assistant states the decision, request or update first. It includes any action, owner and deadline.
3. **Check clarity.** A new subagent receives the draft and only the background the recipient knows. It explains what the message implies and what action it expects. Unless you choose a model, Codex uses its default subagent model and Claude Code uses Sonnet (`model: "sonnet"`). The assistant requests up to 3 clarity reviews, each with a new reader. It asks you about missing facts.
4. **Shorten the message.** Once the wording is clear, the assistant can try up to 2 shorter drafts. A new reader checks each one. The assistant reverts cuts that hurt clarity, completeness or naturalness.
5. **Check the final text.** For longer messages to people or drafts with stock phrases, the assistant can call [`fair-copy`](fair-copy.md) for an edit and check privacy again. For another agent, it checks the inputs, limits and expected format.

A simple one-line acknowledgment needs only the privacy check. If the assistant cannot get an independent reader, it checks the draft itself and reports that limitation.
