# The `fair-copy` skill

`fair-copy` is a skill (a bundle of instructions and scripts loaded for a specific task) that rewrites sentence patterns typical of model-generated prose (such as "it's not X, it's Y", conclusion-style headers and aphoristic closers) and then checks that the rewrite kept every claim the reader needs.

## Call the skill

Ask Claude to "de-claude this", "humanize this" or "this reads like AI", or call `/tagore:fair-copy`. The skill also loads automatically when the deliverable is standing prose for other people: a PR description, commit message, README, doc, report or release note. It leaves fiction, poetry, code and quoted text alone. For an outbound message to another person or agent where perspective, disclosure boundaries and tight wording matter, start with [`send-ready`](send-ready.md).

## The 5 steps of the skill

The skill runs in order using the scripts in `skills/fair-copy/scripts/`:

1. **Find the point:** Claude reads the entire draft and states in one sentence what the reader should take away.
2. **Mechanical scan:** `prose_lint.py` flags known lexical patterns with regex and prints line numbers.
3. **Structural review:** `prose_review.py` sends the title, headers, opening sentence, section closers and isolated one-sentence paragraphs to a model to catch structural tells regex cannot see (such as headers stating conclusions instead of topics).
4. **Rewrite:** Claude rewrites each flagged sentence to state its claim directly and applies "less is more": it stops once the reader has the idea and places examples before explanations. It trims unneeded explanation while keeping every fact required to act, drops generic paragraphs that could move unchanged into another author's piece (or asks the author for specifics), and joins unlinked sentence pairs with "because", "although", "but" or "so" only when the draft supports that link.
5. **Preservation diff:** `prose_diff.py` compares the rewrite against the source for dropped or invented numbers, names, quotes, links and hedges. Dropping text is allowed only when the reader did not need it.

Between steps 3 and 4, Claude can also run `prose_rank.py` to sort sentences by how strongly they stage a finding rather than state it.

Step 3 calls a model API when an API key is configured, and `prose_rank.py` downloads a Hugging Face model; see [Network calls and files written](network-and-files.md) for details.
