# Three draft comparisons for write-blog

The same model drafted posts with four versions of the `write-blog` skill. The reviews showed no overall improvement. The final reviewer preferred the repair and engineering posts from 0.1.0 and the personal essay from 0.3.0.

## Method

Codex used gpt-6.2-sol at medium effort for every draft and review. Each skill version had one independent drafting session with the same three prompts. Each session used only the standalone skill instructions and the prompts. There was no fair-copy pass, browsing, cross-chat context or manual editing.

Each round used a fresh model reviewer. It saw the prompts and both drafts without version labels. It checked fidelity to the prompt, hard constraints and arithmetic before it assessed usefulness, interest, structure, voice and the ending.

Every round reused the same drafts from [0.1.0](baseline.txt). The newer draft appeared first, second and first for A, B and C in 0.2.0 and [0.3.0](../../skills/write-blog/SKILL.md). In 0.2.1 it appeared second, first and second.

The same prompts guided revisions to the skill instructions, so this small test cannot show how the skill performs on new tasks or which edits caused a preference. No readers took part. The test did not measure reader engagement.

## Reviewer preferences

| Round | A · Repair shop | B · Test suite | C · Voice messages |
| --- | --- | --- | --- |
| 0.2.0 | **0.1.0**. The revision added a counting plan the owner had never mentioned. | **0.2.0**. It suggested checking several requests. | **0.1.0**. The revised title doubled the time saved. |
| 0.2.1 | **0.1.0**. The revision proposed another change to shop hours in the owner’s voice. | **0.2.1**. It explained why the wait could take at least 49 minutes even with instant tests. | **0.1.0**. The revision invented a private thought. |
| 0.3.0 | **0.1.0**. The museum opening felt natural and the owner admitted uncertainty. Shelf counts alone cannot show how much time anyone saved. | **0.1.0**. It made the limits of one timing trace clear. The revision did specify which runners could take the job. | **0.3.0**. The listener became the focus of the joke. “Twice the speed” described playback more accurately. |

## Checks before publication

These checks are separate from the preferences. In A, the prompt never says that the six owners were among the eleven. The draft from 0.3.0 implies that they were. A Friday count could include new repairs, so it cannot establish how much earlier those six radios went home.

Check first-person claims with the author. In A, version 0.3.0 suggests a Friday comparison in the owner’s voice. In B, version 0.1.0 says “just as we expected” even though the prompt gives no expectation. Both versions of B use “queue time” for the time the request entered the queue. A reader could take that to mean the duration of the wait.

## Prompts and drafts

The pairs below show the drafts from 0.1.0 and 0.3.0, in that order. The table summarizes the two intermediate versions. Word counts exclude titles.

### A · Repair shop

> Draft a 160–210 word blog post for people who run a small repair business. I call my waiting shelf the museum. Last Wednesday it held 11 repaired radios. I had texted all 11 owners that their radios were ready. We close at five on weekdays. I stayed until seven on Thursday and six owners collected theirs after five. That was one evening. I'm trying another late Thursday next month. I don't know whether it's worth making permanent.

<details>
<summary>0.1.0 · 192 words</summary>

<p><strong>Six radios left the museum after five</strong></p>

<p>I call my waiting shelf the museum. Last Wednesday it held 11 repaired radios. I’d texted all 11 owners to say their radios were ready.</p>

<p>On Thursday I stayed until seven. Between five and seven, six owners came to collect their radios. On a regular weekday we’d have been closed for those two hours.</p>

<p>If you run a repair shop, you can see why I’d want to try that again. You can also see why I’m in no hurry to change the hours on the door.</p>

<p>How many of those six would have come in on Friday anyway? I can tell you exactly how many radios left the museum after five. I can’t tell you how much sooner any of them went home.</p>

<p>I’m trying another late Thursday next month. If you try one too, count what’s on the shelf at five and again when you close. If the shelf is nearly empty at five, you’ve got a different decision to make than if half the repairs go home in the next two hours.</p>

<p>So far I’ve got one evening to go on. I still don’t know whether it’s worth making permanent.</p>
</details>

<details>
<summary>0.3.0 · 188 words</summary>

<p><strong>Six radios left the museum after five</strong></p>

<p>I call my waiting shelf the museum. Last Wednesday it held 11 repaired radios. I had texted all 11 owners to tell them their radios were ready.</p>

<p>We close at five on weekdays. On Thursday I stayed until seven. Six owners collected their radios after five.</p>

<p>If you run a repair shop, you know how much work you can have on a shelf when the work is all done. In this case, the owners knew it was done too. For six of them, the time they came to collect their radios fell outside our usual hours.</p>

<p>What I would like to know is how many of those six would have come in on Friday if I had closed at five on Thursday. A busy couple of hours on Thursday could mean a quiet Friday.</p>

<p>That was one evening. I am trying another late Thursday next month. This time I can count the radios still on the shelf at the end of Friday and compare that number with a Friday after a five o’clock close.</p>

<p>I still do not know whether it is worth making the late Thursday permanent.</p>
</details>

### B · Test suite

> Write a 160–210 word engineering blog post for maintainers, with a practical check. We shrank a test suite from 12 minutes to 7. A pull request still took about an hour to get its first result during our busiest hour. On Tuesday, for one request, the log said queued 14:02, runner started 14:51, finished 14:58. We have no other timing traces. Don't recommend buying anything.

<details>
<summary>0.1.0 · 189 words</summary>

<p><strong>Seven minutes of tests, 49 minutes in the queue</strong></p>

<p>We cut our test suite from 12 minutes to 7. During our busiest hour, a pull request still took about an hour to get its first result.</p>

<p>On Tuesday, the log for one request showed where those minutes went.</p>

<ul>
<li>14:02 — queued</li>
<li>14:51 — runner started</li>
<li>14:58 — finished</li>
</ul>

<p>The tests took seven minutes, just as we expected. The request had already spent 49 minutes waiting for a runner to start them.</p>

<p>For that request, even if the tests had finished the instant the runner started, the first result would still have taken 49 minutes.</p>

<p>That’s the only timing trace we have. It tells us where one request spent its time. We don’t know how often the queue accounts for most of the wait.</p>

<p>Before you pick another slow test to work on, open the log for a recent pull request that kept someone waiting. Subtract the queue time from the start time, then the start time from the finish time.</p>

<p>If most of the time went into the run, look for the slowest tests. If most went into the queue, check which jobs were using the runners while that request waited.</p>
</details>

<details>
<summary>0.3.0 · 189 words</summary>

<p><strong>Seven minutes of tests, 49 minutes in the queue</strong></p>

<p>We cut the time it takes to run our test suite from 12 minutes to 7. During our busiest hour, a pull request still took about an hour to get its first result.</p>

<p>Where did the other minutes go? On Tuesday, the log for one pull request gave us three times.</p>

<ul>
<li>14:02 — queued</li>
<li>14:51 — runner started</li>
<li>14:58 — finished</li>
</ul>

<p>The runner is the machine that runs the tests. This request waited 49 minutes for a runner and spent seven minutes on it. Even if the tests had finished the instant the runner started, the first result would still have taken 49 minutes.</p>

<p>We have no other timing traces. That one log tells us where this request spent its time. How often does the same thing happen?</p>

<p>Pick a recent pull request that took a long time to get its first result. Subtract the queue time from the start time, then the start time from the finish time.</p>

<p>If most of the time went into the tests, check which tests ran longest. If most of it went into the queue, check which jobs occupied the eligible runners while the request waited.</p>
</details>

### C · Voice messages

> Rewrite my blog draft as a short personal essay under 140 words. Keep it wry. No advice. "My mum sends me voice messages when she goes for walks. I used to play them at twice the speed. On Sunday I changed it back because I couldn't tell what bird she was asking about. There was nearly half a minute where she didn't speak. She was waiting for it to sing again. I still can't name the bird."

<details>
<summary>0.1.0 · 78 words</summary>

<p><strong>The bird at half speed</strong></p>

<p>My mum sends me voice messages when she goes for walks. I used to play them at twice the speed.</p>

<p>On Sunday I couldn’t tell what bird she was asking about, so I put her back to normal speed.</p>

<p>For nearly half a minute she didn’t say a word.</p>

<p>She was waiting for it to sing again.</p>

<p>It turns out I’d been making my mum wait for a bird twice as fast.</p>

<p>I still can’t name the bird.</p>
</details>

<details>
<summary>0.3.0 · 78 words</summary>

<p><strong>Twice the speed</strong></p>

<p>My mum sends me voice messages when she goes for walks. I used to play them at twice the speed.</p>

<p>On Sunday I put the speed back to normal because I couldn’t tell what bird she was asking about.</p>

<p>For nearly half a minute Mum didn’t say a word. She was waiting for the bird to sing again.</p>

<p>It turns out I’d been listening to my mum wait at twice the speed.</p>

<p>I still can’t name the bird.</p>
</details>
