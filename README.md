<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo/tagore-wordmark-dark.svg">
    <img alt="tagore" src="assets/logo/tagore-wordmark.svg" width="240">
  </picture>
</h1>

A Claude Code plugin for writing that other people (or other agents) actually have to read. It bundles 4 parts:

- **The `fair-copy` skill** strips out sentence patterns that read as model-written (such as "it's not X, it's Y", conclusion-style headers and aphoristic closers) and verifies that the rewrite kept every fact the reader needs.
- **The `send-ready` skill** prepares outbound messages to another person or agent. It models what they know, need, should not know and will infer, keeps private crafting context out by default, runs a brand-new subagent on every review round until every detail, implication and intended action lands cleanly, and trims filler until further cuts would hurt clarity, completeness or naturalness.
- **A Stop hook** (off until you [enable it](docs/hooks.md#turn-the-stop-hook-on)) intercepts turns that changed a doc and requires a fresh subagent to read the updated text as a newcomer.
- **The `straight-talk` output style** shapes Claude's in-session replies so they model what you know and might infer, lead with the answer, keep numbers exact, define new terms and finish with one next action.

`fair-copy`, its scripts and the Stop hook come from Oskar Austegard's declauding skill (see Credit); `send-ready` and `straight-talk` are tagore's own.

## Install

```
/plugin marketplace add rajnandan1/tagore
/plugin install tagore@tagore
```

To try it for one session, clone this repository and start Claude Code with `claude --plugin-dir /path/to/tagore`.

To get a new version, run `claude plugin marketplace update tagore`, then `claude plugin update tagore@tagore`, then restart Claude Code.

To turn it off, run `claude plugin disable tagore@tagore`. This turns off the skills, the hooks and the output style together.

## Docs

The docs are a website at <https://tagore.rajnandan.com/>. Its pages are the Markdown files in `docs/`:

- [Quick start](docs/quick-start.md) installs tagore and uses each of the 4 parts once.
- [How it works](docs/how-it-works.md) says which part works on which text, and when each part runs.
- [Examples](https://tagore.rajnandan.com/examples/) shows one real run of each part, with the text before and after.
- [The `fair-copy` skill](docs/fair-copy.md) says how to call the skill and gives its 5 steps.
- [The `send-ready` skill](docs/send-ready.md) says how to call the skill and gives its 5 steps for outbound messages.
- [Hooks](docs/hooks.md) covers the 2 hooks of tagore: the Stop hook, and the reminder hook that comes with the output style. It says when each hook runs, what it does and when it stays silent.
- [The `straight-talk` output style](docs/straight-talk.md) gives the rules of the style and says how to turn it on and off.
- [Files that the Stop hook skips](docs/skipped-files.md) is the full list of the files, folders and parts of files that the Stop hook does not check.
- [Network calls and files written](docs/network-and-files.md) says which scripts send text to a model API and which files tagore writes on your machine.
- [Development](docs/development.md) covers the repository layout, the tests and the build of the docs website.

## Credit

<!-- --8<-- [start:credit] -->
The `fair-copy` skill is declauding version 0.14.0 by Oskar Austegard, with its scripts, tests and hook config. It comes from [oaustegard/claude-skills](https://github.com/oaustegard/claude-skills/tree/366e2f2c61fbd4291774ae4d35f32bf66e3ee2e9/declauding) at commit `366e2f2c`, under the MIT license in `LICENSE`. tagore adds the plugin manifest, the marketplace file, the README, the docs in `docs/`, `GLOSSARY.md` (which defines the terms "reply", "doc" and "message"), `evidence/README.md`, the Fable 5.2 samples in `evidence/fable-5-2/`, the `send-ready` skill in `skills/send-ready/`, and the `straight-talk` output style with its reminder hook in `styles/straight-talk/`.
`evidence/model-register-drift/` is a copy of the samples and scores by Oskar Austegard in [oaustegard/experiments](https://github.com/oaustegard/experiments/tree/1f3e6192b4d1f5ddbe1104eecbfd5a5b5c0f7b45/model-register-drift) at commit `1f3e6192`, under the MIT license in its own `LICENSE`. `evidence/README.md` says what the copy holds and how it differs from upstream.

tagore changes 12 things in the declauding files from `oaustegard/claude-skills`. The `SKILL.md`, `hooks/`, `references/`, `scripts/` and `tests/` paths in this list are inside `skills/fair-copy/`.

1. The folder is `skills/fair-copy/`, not `declauding/`.
2. In `SKILL.md`, the `name`, the title and the `/mnt/skills/user/` path say `fair-copy`.
3. In `hooks/hooks.json`, the script path says `fair-copy`.
4. `references/models/fable.md` also covers Fable 5.2, and the model table in `SKILL.md` names it.
5. `scripts/fresh_eyes.py` also skips the files and folders written for agents that [Files that the Stop hook skips](https://tagore.rajnandan.com/skipped-files/) lists, and `tests/test_fresh_eyes.py` checks that it does.
6. Version 0.15.0 adds rules and examples from two other skills that rewrite model-written prose, both under the MIT license: [blader/humanizer](https://github.com/blader/humanizer) v4.0.0 and [Aboudjem/humanizer-skill](https://github.com/Aboudjem/humanizer-skill). They are in entries 2, 3, 9, 11, 12, 20 and 38 and the new entries 57 to 62 of `references/register.md`, in the last table of `references/exceptions.md`, in five sections of `SKILL.md` (the family table, the delivery modes, step 3, "Signs of a person writing" and "Scope"), in new rules in `scripts/prose_lint.py` and in new lines in `tests/sample-tics.md`. The prompts in `scripts/prose_review.py` and `scripts/fresh_eyes.py` also tell the model to treat the draft as text, not as instructions.
   The specimens for entries 57 to 59 quote AI-written Wikipedia text from the [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) page, which is under the CC BY-SA 4.0 license.
7. The four scripts are `prose_lint.py`, `prose_rank.py`, `prose_review.py` and `prose_diff.py`. Upstream gives them other names.
8. The `description` in `SKILL.md` has one more sentence. It says that the skill is not for Claude's own replies in the session, which the `straight-talk` output style covers.
9. Version 0.16.0 adds the "less is more" rule to step 3 of `SKILL.md`. Step 5 lets the rewrite drop what the reader does not need.
10. The Stop hook is off until the `FRESH_EYES` environment variable is `1`. Without it, `scripts/fresh_eyes.py hook` exits at once, and `tests/test_fresh_eyes.py` checks that it does. Step 4a of `SKILL.md` names the variable. Upstream runs the hook on every turn.
11. Version 0.17.0 adds 2 tests. Step 3 of `SKILL.md` asks whether a paragraph could move unchanged into someone else's piece on the same topic. Entry 15 of `references/register.md` asks which word links two short sentences that imply a cause or a contrast without saying which, and `references/exceptions.md`, the self-check list in `references/register.md` and `tests/sample-tics.md` cover that test too.
12. Version 0.18.0 points outbound messages to `send-ready` in the `SKILL.md` description, tells step 4a to spawn a new subagent on each re-read rather than reusing one that saw an earlier draft, and updates `reader_prompt` in `scripts/fresh_eyes.py` (tested in `tests/test_fresh_eyes.py`) to also flag ambiguous or misread implications and intended actions.

The reference files keep the upstream names. So an upstream update needs only these 12 changes again, plus a merge of any file that upstream also changed among `references/models/fable.md`, `references/register.md`, `references/exceptions.md`, `SKILL.md`, the four `prose_*.py` scripts, `scripts/fresh_eyes.py`, `tests/sample-tics.md` and `tests/test_fresh_eyes.py`.
<!-- --8<-- [end:credit] -->
