# The `write-tweet` skill

Use `write-tweet` to write or revise a post for X (Twitter). After you [install Tagore](quick-start.md#1-install-the-plugin), start your request with `$tagore:write-tweet` in Codex or `/tagore:write-tweet` in Claude Code.

The skill tries three angles. What will readers recognize from their own lives? What can they use today? What claim might they want to debate?

By default, you get one post that a reader can share without extra context. Ask for all three versions to compare them. If you want replies or visits to a link, say so in your request.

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

- For a thread, ask for the number of posts you want. The first post gives readers the main point even if they never see the rest.
- For a quote post, include the original post and your view. If you want replies, describe a decision that readers can help you make.
- For a launch, give the assistant the public link and what people can try there. State which results came from internal tests.

The skill checks each standard post against [X's character limit](https://docs.x.com/fundamentals/counting-characters). It returns the draft in chat and does not publish it.

## How X ranks posts

You can also ask how [X's For You feed](https://github.com/xai-org/x-algorithm) treats a post. For example, does one copied link count as 28 likes?

No. X predicts the chance that a particular reader will take each action. The [weights in the code](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/params.rs#L4-L47) multiply those predictions. They do not convert one actual action into another.

The skill includes source notes in `skills/write-tweet/references/ranking.md`. They separate the published rules from advice about what to write. The code cannot predict how many people will share your draft.
