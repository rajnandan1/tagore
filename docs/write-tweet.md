# The `write-tweet` skill

Use `write-tweet` to write or revise a post for X (Twitter). After you [install Tagore](quick-start.md#1-install-the-plugin), start your request with `$tagore:write-tweet` in Codex or `/tagore:write-tweet` in Claude Code.

An angle is a way to approach the same idea. For an open brief, the assistant explores up to seven angles. These cover the problem, its importance, a personal experience, an observation, practical steps, a list and a hard truth.

The assistant tries three drafts and returns one post by default. You can ask for just the angles, all three drafts or a specific approach.

## Start without a topic

You can use `$tagore:write-tweet` or `/tagore:write-tweet` alone. The assistant asks one question at a time. Here is a sample exchange.

> **Assistant** What did you have to explain twice this week?
>
> **You** Why a small fix took three days to ship.
>
> **Assistant** When was the fix ready?
>
> **You** Tuesday. We release on Fridays. I want other teams to check how long their fixes wait.

That gives the assistant enough for a post.

> Our fix was ready Tuesday. It shipped Friday.
>
> We release on Fridays.
>
> Pick your last five fixes. How much time did you spend fixing the problem? How much time did the fix spend waiting for release day?

If you already have a topic or a draft, the assistant can start there. If a claim lacks support, it can omit the claim or ask for the missing fact.

## Use your bookmarks

> Use my X bookmarks. Suggest three ideas for a post about product design.

With your request and a browser signed in to X, the assistant can read up to five recent [bookmarks](https://help.x.com/en/using-x/bookmarks) by default. You can also specify a post, account or article. If the assistant cannot access a source, you can paste the relevant text.

The assistant looks for a structure you can reuse, such as a decision followed by its cost. It asks what you agree with or want to challenge. You can reply “2, but I disagree with the conclusion.” A bookmark alone tells the assistant nothing about your opinion.

## Keep drafts and preferences

The assistant keeps new work in chat by default. These requests use [local files](network-and-files.md#write-tweet) that Codex and Claude Code share.

| Request | Result |
| --- | --- |
| “Remember that I write for first-time founders. Skip hashtags.” | Saves two preferences for future chats. |
| “Save this idea.” | Saves one idea for later. |
| “Keep my draft history.” | Saves chosen ideas and drafts as you work. Keeps revisions together. |
| “What did I leave unfinished?” | Lists saved ideas and drafts you can resume. |
| “Mark the release post as done.” | Records that you finished the draft. |
| “I published the release post.” | Records your report of publication. |
| “Show me the first version.” | Retrieves a previous revision. |
| “Stop keeping history.” | Stops automatic saves. Existing entries stay available. |

The skill never publishes a post. A request for one draft can override a saved preference without changing it.

## A topic without notes

> Write a viral tweet about naming files.

Here is one draft from a test of the skill.

> How fast can you find Maya Chen’s résumé in this recruiter’s Downloads folder?
>
> Resume.pdf<br>
> Resume (1).pdf<br>
> Maya Chen - Resume.pdf<br>
> Resume (2).pdf<br>
> Resume (3).pdf
>
> Now try to find Leo’s.

A job seeker can see why a recruiter wants a name in the filename. The example gives them a reason to send the post to a friend who plans to apply.

## Pottery class example

The [pottery teacher's notes](write-blog.md#pottery-class-example) also work for a short post. Try this request with the notes.

> Write one post for other pottery teachers. Give me two openings and recommend one.

The first opening can put the reader in the teacher's place.

> I nearly bought a third pottery wheel.

The second connects the purchase to the class schedule. It gives another teacher a reason to check the bus timetable before they order equipment.

> I nearly bought a third pottery wheel for a class that ends 50 minutes after the last bus leaves.

Here is a complete post with the second opening.

> I nearly bought a third pottery wheel for a class that ends 50 minutes after the last bus leaves.
>
> 14 people wanted an after-work class. Two paid for Thursday. I called 5 of the 12 who didn't book. Four mentioned the bus.
>
> The third wheel is still in somebody else’s shop.

The teacher spoke to five people. The draft leaves open why the other seven did not book. It also keeps the last line the teacher asked for.

## Other requests

- For a longer post, try “Give me one longer post in plain prose. Use one example and explain how it led to my conclusion.”
- For a thread, ask for the number of posts you want. The first post gives readers the main point even if they never see the rest.
- For a quote post, include the original post and your view. If you want replies, describe a decision that readers can help you make.
- For a launch, give the assistant the public link and what people can try there. State which results came from internal tests.

The skill checks each standard post against [X's character limit](https://docs.x.com/fundamentals/counting-characters). It returns the draft in chat and does not publish it.

## How X ranks posts

You can also ask how [X's For You feed](https://github.com/xai-org/x-algorithm) treats a post. For example, does one copied link count as 28 likes?

No. X predicts the chance that a particular reader will take each action. The [weights in the code](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/params.rs#L4-L47) multiply those predictions. They do not convert one actual action into another.

The skill includes source notes in `skills/write-tweet/references/ranking.md`. They separate the published rules from advice about what to write. The code cannot predict how many people will share your draft.

## Where the writing exercises came from

Dan Koe's [article](https://x.com/thedankoe/status/2138661934849540135) and [interview](https://app.eden.so/w/dan-s-workspace/notes/e17186d2-18f8-4efa-829a-1571b186e87a) suggest ways to find a point of view and try it in different forms. Eden's [Idea Engine](https://eden.so/skills/idea-engine/) and [Short-Form Specialist](https://eden.so/skills/short-form-specialist/) informed how the skill reuses saved ideas and checks for repetition. You can use these exercises without an Eden account.
