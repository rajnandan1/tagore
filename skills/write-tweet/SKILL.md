---
name: write-tweet
description: Draft or revise X (Twitter) posts, quote posts and threads from a topic, notes or a link. Use for tweet openings, requests to go viral on X and questions about how the For You feed ranks posts. Skip private messages and files in scratch/ or .scratch/.
metadata:
  version: 0.1.0
---

# Write a post for X

Write a post one reader can send to another, even if neither follows the author. X's For You feed predicts what each reader will do. Never promise reach or assign a virality score.

For questions about ranking, reach or posting frequency, consult [the evidence from X's code](references/ranking.md). Distinguish code behavior from editorial advice. If the user only asks a question, answer it and stop.

## 1. Establish the facts

Read the draft, notes and any source the user wants you to use. Keep the author's voice. A writing sample can supply rhythm and humor. Use the author's account for what they did, thought or felt. Keep private context out of the post.

With only a topic, find a surprising fact you can check, an observation the reader can test or a clearly hypothetical example. If the point depends on a missing fact or an inaccessible source, ask one specific question. Otherwise write from what you have.

Continue when you can trace each factual claim to its source, including numbers, quotes and anything an “I” or “we” implies.

## 2. Try three angles

Privately draft one version per angle. For a thread, try three opening posts. For each version, picture two specific people and fill in the blanks in “___ sends this to ___ because ___.”

- **Recognition.** Show a moment both know well. A joke works when they recognize the detail behind it.
- **Use.** Give them a check they can try today or a mistake they can avoid.
- **Argument.** Make a claim that settles a disagreement or gives someone a reason to challenge it. Show where it holds.

For a general request to go viral, choose the one a stranger could forward with the least explanation. If the user wants replies, show a decision that another person's experience could change. For quotes, give readers a claim they can build on. For visits, give one useful result and say what the link adds.

Keep the strongest candidate the evidence supports. Discard any angle that needs an invented detail.

## 3. Write the post

Open with the result or the detail that makes it surprising. Give the evidence or consequence in the same post. Cut lines the reader could lose without changing the point. Keep the numbers needed to understand the comparison.

Replace requests for likes, reposts or keyword replies with the useful detail itself. Keep a genuine invitation, such as a signup link or a question whose answer matters. Aim criticism at a decision or claim.

- **Thread.** Make the first post useful on its own. Give each later post a new piece of evidence, complication or next step. Keep a qualification with the claim it limits.
- **Quote post.** Check what the original says. Add a distinct example or explain exactly where the author agrees or differs.

Stop when the opening makes sense alone and the post delivers what it promises.

## 4. Read it as a stranger

Revise until each answer is yes.

1. Can the intended reader share this without an explanation?
2. Does every claim match the source in scope and certainty? Check the arithmetic, units, time span and who each count includes. Distinguish advice from what the author did.
3. Does each standard post fit [X's 280-character limit](https://docs.x.com/fundamentals/counting-characters), including spaces, line breaks and thread numbers?

Count with `twitter-text` if available. Otherwise use a local tool and leave room if unsure. Each recognized URL counts as 23, each emoji sequence as 2 and most Chinese, Japanese and Korean characters as 2. Honor a request for a longer post.

## 5. Return the copy

Give one ready-to-paste post by default. Separate the posts of a thread. For a narrower edit, return only the requested part. If the user wants alternatives, give distinct angles and recommend one unless they want only copy.

Keep any necessary source notes outside the post. Leave publishing to the user.

## Worked example

In this hypothetical example, an engineer reports that continuous integration (CI) took 14 minutes. The build cache saved 2 minutes, but writing it took 9. After the team removed it, CI took 7 minutes.

> Our CI took 14 minutes. We spent 9 of them saving a cache that made the build 2 minutes faster.
>
> We deleted the cache. CI now takes 7 minutes.

An engineer sends this to the teammate who owns the build because they can compare the time their cache saves with the time it costs.
