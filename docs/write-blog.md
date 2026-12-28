# The `write-blog` skill

Use `write-blog` to turn notes into a blog post or to revise a draft that loses readers halfway through. For a sentence edit that keeps the structure, use [`fair-copy`](fair-copy.md).

## Pottery class example

After you [install Tagore](quick-start.md#1-install-the-plugin), start a request with `$tagore:write-blog` in Codex or `/tagore:write-blog` in Claude Code. Try these sample notes.

> Write a short post for other pottery teachers. Fourteen people on our signup sheet said they wanted a wheel class after work. I nearly ordered a third wheel before we even offered the class. Two paid for Thursday at six. I called five of the other twelve. Four said the last bus left at 7:10. Class ends at eight. We are trying Saturday morning next. I do not know if it will fill. Keep my line “The third wheel is still in somebody else’s shop.”

### Sample post

> **The 7:10 bus and the third wheel**
>
> Fourteen people on our signup sheet said they wanted a wheel class after work. I nearly ordered a third wheel.
>
> We offered the class for Thursday at six. Two people paid.
>
> I called five of the other twelve. Four told me the last bus left at 7:10. Our class ends at eight.
>
> Before you buy another wheel, ask a few people who didn’t book what time they’d need to leave your studio to get home.
>
> We’re trying Saturday morning next. I don’t know if it’ll fill.
>
> The third wheel is still in somebody else’s shop.

Why put the bus in the title? The class ends 50 minutes after the last bus leaves. That detail explains why the teacher can try a different time before buying more equipment.

“Ask for feedback” would leave a teacher to guess what to ask. The question about the trip home gives them a way to check their own schedule. Four people mentioned the bus. The writer leaves open whether the Saturday class will fill.

The last line works because the reader now knows why the wheel is still in the shop. A practical guide could end with the question for students.

## Your draft

Give the assistant a topic or paste a draft. It helps to name your reader and include a detail that changed your mind. A sample of your own prose helps the assistant keep your voice.

By default you get a title and the post. You can ask for just an outline or two alternative openings. If the story depends on an experience only you can describe, the assistant asks for it. The skill does not publish the post.

You can use your notes as the only source. Before you publish, check what the draft says you did, felt or plan to do. In the pottery example, the teacher called five people. The notes give no reason to assume the other seven also had trouble with the bus.

When both [`fair-copy`](fair-copy.md) and `python3` are available, Tagore also runs the `fair-copy` scripts for the final edit. Otherwise the assistant reviews the draft itself and returns the post. In Claude Code, the review script can send excerpts to Google or Anthropic if you have set an API key. See [which text leaves your machine](network-and-files.md#which-text-leaves-your-machine) for both agents.

## Sources

[Dan Koe's essay on X](https://x.com/thedankoe/status/2010751592346030461) explores why people abandon New Year's resolutions. He returns to that question from several angles before he gives readers an exercise. That progression inspired `write-blog`.

On 28 December 2026 we reviewed 30 other posts by Koe. We found 31 eligible originals in public listings, which can omit posts. We read all 24 X Articles and six of the seven single posts with at least 300 words. We excluded the original essay from the counts and rankings.

The model that reviewed the text judged that all 24 articles gave readers a reason to reconsider a problem and a task or example they could use. It found an obstacle in 23 openings. Only two openings previewed a specific method the author explained later. In [one article about speaking clearly](https://x.com/thedankoe/status/2011827303962329458), a failed attempt to improvise gives readers a reason to prepare a few ideas they can use again.

We ranked all 31 posts by likes and by bookmarks. Nine posts appeared in both top tens. We also looked at the ten closest to the middle of both rankings. These posts had fewer views at the median. They had a higher median rate of bookmarks per 1,000 views (9.21 compared with 5.64 in each top ten). The counts cannot tell us which writing choices made a post popular.

For a practical post, the skill looks for a problem the reader recognizes and a way to test an explanation. A personal essay can end on a detail that now means something different to the reader. It works without access to X or the study.

[Study methods, results and data](https://github.com/rajnandan1/tagore/tree/main/evidence/write-blog)
