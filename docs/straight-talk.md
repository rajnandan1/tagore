# The `straight-talk` output style

`straight-talk` is an optional set of instructions for replies in Claude Code and Codex. It shapes replies written to you inside the session, while outbound messages go to [`send-ready`](send-ready.md) and docs stay with [`fair-copy`](fair-copy.md).

In Codex, [enable the two style hooks](hooks.md#codex). Codex reads the same instructions at session start and receives a reminder with each prompt. To disable the style, set `"straight-talk": false` in `~/.codex/tagore.json` and start a new chat. If you set `TAGORE_STRAIGHT_TALK`, that variable takes priority.

The style gives the assistant these rules for replies.

- Start an explanation from what happens to a person: what they do, what goes wrong and what changes for them. How the system does it comes after that, if you need it.
- Model your perspective: remind you in a few words of any earlier term, option or decision the reply depends on, supply what you missed from unseen tool calls and files, leave out working steps, and state limits so a short answer never implies unrun checks or unmade changes.
- Put the answer, result or warning in the first sentence.
- When a change has mixed results, or you ask what went wrong with it, say first whether things are better or worse overall, or that it is too early to tell. Then mark each problem fixed or open.
- Keep units and conditions attached to every number, state what was not checked, and never let simpler words widen a claim.
- Cut what you do not need, keep the words that make an idea clear, and show an example before explaining.
- Define new terms in one short clause at their first use in each reply. Use one everyday name per thing, with the code name in brackets once if you will type it or search for it.
- Write each list item, table cell and line you may paste so that it makes sense when read alone: who does what, what happens to people, and the plain meaning of any term, even one defined earlier in the reply.
- Join two dependent ideas in one sentence using the word that links them ("because", "although", "but" or "so").
- Ask at most one question per sentence, and finish on the blocking question or one concrete next action.
- Avoid em dashes, "it's not X, it's Y", rhythm lists of three and decorative emoji, and reserve bold for short labels at the start of list items.

In Claude Code, switch the style on with `/output-style tagore:straight-talk` and back off with `/output-style default`; either change takes effect on your next message and is saved in the project's `.claude/settings.local.json`. To enable it across all projects, add `"outputStyle": "tagore:straight-talk"` to `~/.claude/settings.json`.

Claude Code activates only one output style at a time, so `straight-talk` replaces whatever you had set (such as the built-in Concise style) without imposing a hard word or line cap. Because a custom style normally drops Claude Code's built-in coding instructions, `styles/straight-talk/straight-talk.md` sets `keep-coding-instructions: true` so coding behavior stays intact.

Claude Code sends `styles/straight-talk/straight-talk.md` with every request, so tagore caps the file at 5,000 bytes (enforced in tests). Because an output style is guidance rather than a hard check, [the reminder hook](hooks.md#the-reminder-hook) injects a one-line recap on every turn to prevent drift in long sessions.
