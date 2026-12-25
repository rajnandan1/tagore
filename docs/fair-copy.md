# The `fair-copy` skill

`fair-copy` edits technical prose and checks that the rewrite kept each claim the reader needs. For example, it can replace a vague section title with the name of the feature.

## Call the skill

In Codex, call `$tagore:fair-copy`. In Claude Code, call `/tagore:fair-copy`. Both agents can select the skill when you ask them to edit a README, PR description, commit message, report or release note. You can also ask to "de-claude this" or "humanize this".

Paste a draft to receive the rewrite in chat. If you give the assistant a file path, it edits that file in place.

The skill leaves fiction, poetry, code and quoted text alone. For a message to a person or another agent, start with [`send-ready`](send-ready.md).

## The 5 steps of the skill

The skill runs in order using the scripts in `skills/fair-copy/scripts/`:

1. **Find the point:** The assistant reads the entire draft and states in one sentence what the reader should take away.
2. **Mechanical scan:** `prose_lint.py` uses regular expressions to find repeated phrases and prints line numbers.
3. **Structural review:** `prose_review.py` selects the title, headers, opening sentence, section closers and isolated one-sentence paragraphs. A model checks these passages for patterns that regular expressions can miss.
4. **Rewrite:** The assistant rewrites each flagged sentence to state its claim directly and applies "less is more": it stops once the reader has the idea and places examples before explanations. It trims unneeded explanation while keeping every fact required to act, drops generic paragraphs that could move unchanged into another author's piece (or asks the author for specifics), and joins unlinked sentence pairs with "because", "although", "but" or "so" only when the draft supports that link.
5. **Preservation diff:** `prose_diff.py` compares the rewrite against the source for dropped or invented numbers, names, quotes, links and words that limit certainty. Dropping text is allowed only when the reader did not need it.

Step 3 checks the structure of the draft. After step 4, a new reader checks the rewritten files for details that need prior context. If no independent reader is available, the assistant reviews the files itself and reports the limitation.

Between steps 3 and 4, the assistant can also run `prose_rank.py` to find sentences that announce a result before they state it.

In Codex, step 3 uses `--emit-prompt` for review within Codex. In Claude Code, step 3 calls a model API if you set an API key. Otherwise, the script prints the prompt for Claude. The optional script `prose_rank.py` downloads a Hugging Face model. See [Network calls and files written](network-and-files.md) for details.
