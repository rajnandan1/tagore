# Writing choices in 30 posts by Dan Koe

In [an article about speaking](https://x.com/thedankoe/status/2011827303962329458), a failed attempt to improvise on a podcast explains why a speaker might rehearse a few ideas. A musician’s familiar sound stands for the speaker’s core ideas. Variations on a song show how a speaker can refine an idea. The reader can then write out a problem, its consequence and a solution. The line numbers in this report refer to temporary copies of the posts. We removed the copies after the study. Use the links to read the public posts.

We used a language model to identify writing choices in 24 X Articles and six long single posts. In all 24 X Articles, it found a reason to reconsider the initial problem and a task or worked example a reader could use. It found an obstacle in 23 openings. Only two openings previewed a particular method or result that the article later supplied. These observations helped shape [`write-blog`](../../docs/write-blog.md). They give no rule for how to write a popular post.

The [draft comparison](draft-test.md) shows how four versions of the skill handled three writing tasks.

## Previews, endings and worked examples

- **A specific preview.** [The article on a morning work hour](https://x.com/thedankoe/status/2125643815122002300) opens with a time limit and a priority. The ending gives a way to choose what to produce in that hour (4–8, 175–195). [The article on strategic perspectives](https://x.com/thedankoe/status/2016200242690195509) previews a sequence that starts with a single point of view and adds time as a fifth dimension (16, 33–36, 167–176).
- **A change of question.** [The article on persuasion](https://x.com/thedankoe/status/2073418764058825045) starts with a choice of tools. It asks who would pay for the work, then returns to that choice to explain how a message can appeal to a buyer (4–16, 197–201, 225–227).
- **A worked example.** [The personal assessment](https://x.com/thedankoe/status/2023779299367809063) gives readers a way to score twelve areas of their own lives (45, 187–206). The example gives a score but no way to check the percentile in the title.

## Sample and sources

On 28 December 2026, the Articles tab on X required a login. [xdeCocoon](https://articles.xdecocoon.com/en/authors/thedankoe/) (pages 1–2) and [teapawt](https://www.xitter.cf/thedankoe/articles) (pages 1–3) listed the same 25 articles. The fourth teapawt page was empty. The [public X profile](https://x.com/thedankoe) showed only five posts. We also screened the [indexed post feed](https://www.xitter.cf/thedankoe) from 21 December 2026 back to 30 August 2024 for single posts of at least 300 words. We excluded replies, quotes, reshares and threads.

The [essay about New Year’s resolutions](https://x.com/thedankoe/status/2010751592346030461) inspired the first version of the skill. We excluded it before selection or ranking. That left 24 native X Articles and seven single posts dated 18 November 2024 to 13 December 2026. Public listings can miss posts. This sample gives no all-time ranking.

[posts.json](posts.json) gives each public status link, the date X displayed in India, a short subject where known, the format and word count. We took exact counts from each post's own X status on 28 December, at separate times. The listings served only to find posts. We ranked one post, the reserve, without assessing its text or assigning a subject. We stored IDs as strings to preserve all digits. Rates use 1,000 × count ÷ views, rounded to six decimals.

### Selection for review

We ranked all 31 by each raw count, highest first, with ties in ascending ID string order. To avoid duplicate reads, we took the first ten by bookmarks, then the first ten by likes among those left. Nine overlaps meant that the second set extended to likes rank 20.

For the last ten places, we used the smallest sums of absolute distances from the median counts (7,447 likes and 15,769 bookmarks). We also checked the original plan, which used the sum of the distances from rank 16 in each list. Both methods selected the same ten remaining posts, with the same tie rule. These last ten places covered the lower end of the rankings. The [reserve](https://x.com/thedankoe/status/1870141634291110158) ranked 31st by likes and 30th by bookmarks.

### Comparison groups

We formed the comparison groups separately from the selection for reading. We used all 31 posts, including the reserve. The middle group has the ten smallest values of `abs(likes_rank - 16) + abs(bookmarks_rank - 16)`, with the same tie rule. All three groups contain only articles. The top tens share nine posts. Neither top ten overlaps the middle ten.

| Most bookmarks | Most likes | Middle, nearest first |
| --- | --- | --- |
| [Multiple interests](https://x.com/thedankoe/status/2010042119121957316) | [Focus and rest](https://x.com/thedankoe/status/2012956603297964167) | [Creative judgment](https://x.com/thedankoe/status/2036824811712942576) |
| [Speaking clearly](https://x.com/thedankoe/status/2011827303962329458) | [Multiple interests](https://x.com/thedankoe/status/2010042119121957316) | [Persuasion and career choices](https://x.com/thedankoe/status/2073418764058825045) |
| [Focus and rest](https://x.com/thedankoe/status/2012956603297964167) | [Speaking clearly](https://x.com/thedankoe/status/2011827303962329458) | [A business around interests](https://x.com/thedankoe/status/2107151068446789829) |
| [Career exploration](https://x.com/thedankoe/status/2132159151375876178) | [Career exploration](https://x.com/thedankoe/status/2132159151375876178) | [Strategy and tactics](https://x.com/thedankoe/status/2086197754452377955) |
| [Retention through projects](https://x.com/thedankoe/status/2081415714636996844) | [Retention through projects](https://x.com/thedankoe/status/2081415714636996844) | [Strategic perspectives](https://x.com/thedankoe/status/2016200242690195509) |
| [Personal assessment](https://x.com/thedankoe/status/2023779299367809063) | [Goals and approval](https://x.com/thedankoe/status/2098813973714149757) | [Writing to learn](https://x.com/thedankoe/status/2077513202527773093) |
| [Skills and independent decisions](https://x.com/thedankoe/status/2009320195848872014) | [Personal assessment](https://x.com/thedankoe/status/2023779299367809063) | [Teaching from experience](https://x.com/thedankoe/status/2112586533610156368) |
| [AI and sustained interest](https://x.com/thedankoe/status/2117664712532123680) | [AI and sustained interest](https://x.com/thedankoe/status/2117664712532123680) | [Automation and employment](https://x.com/thedankoe/status/2069186019560394833) |
| [Goals and approval](https://x.com/thedankoe/status/2098813973714149757) | [Skills and independent decisions](https://x.com/thedankoe/status/2009320195848872014) | [Delegating digital work](https://x.com/thedankoe/status/2093051293078261973) |
| [Habit design](https://x.com/thedankoe/status/2101361833940791607) | [A morning work hour](https://x.com/thedankoe/status/2125643815122002300) | [Meaning in work](https://x.com/thedankoe/status/2014022520513634718) |

The table below gives the median for each metric across the posts in each group. We calculated each rate before taking the median, using unrounded values. The middle group had a lower median view count and a higher median bookmark rate than either top ten. Posts differed in age and exposure. The counts cannot establish what caused those differences.

| Group | Views | Likes | Bookmarks | Likes per 1,000 views | Bookmarks per 1,000 views |
| --- | ---: | ---: | ---: | ---: | ---: |
| Most bookmarks | 10,063,148 | 22,572.5 | 52,378 | 2.79 | 5.64 |
| Most likes | 10,063,148 | 22,572.5 | 52,378 | 2.79 | 5.64 |
| Middle | 1,745,377.5 | 7,351 | 14,496.5 | 5.04 | 9.21 |
| Middle after ranking only 24 articles | 2,716,081.5 | 10,639.5 | 22,781.5 | 4.01 | 9.11 |

We ranked the 24 articles from scratch with center 12.5 to check the effect of the seven single posts. Both top tens stayed the same. The new middle ten kept six of the original middle ten and added [skills](https://x.com/thedankoe/status/2009320195848872014), [AI and attention](https://x.com/thedankoe/status/2117664712532123680), [habit design](https://x.com/thedankoe/status/2101361833940791607) and [a morning work hour](https://x.com/thedankoe/status/2125643815122002300). It now shares three articles with each top ten, four distinct articles in all. In the data, `all_groups` uses all 31 posts. `article_groups` uses only articles and is null for single posts.

## Text review and feature definitions

Reverse Engineer Anything (REA), the tool we used to inspect each post, could not load X directly. We used the browser tool `ego-browser` to capture the public text visible on X. REA then read plain local copies. The model assessed each post without counts or group labels. The feature counts reflect the model’s judgments. The `rea_evidence_id` values identify captures within the study session. The `locators` give line numbers in the local copies for features the model or audit found. Line breaks on X can differ.

The opening covered the first 150 body words. We excluded the title, read time and author. The ending was the last 15% of the body after excluding promotion and sign-off. For a post without a title, the first line served as the headline and counted toward the body. Each feature has a value of 1 for present, 0 for absent or null for unreadable or indeterminate. The reserve has null for the entire assessment.

- `promise` The title names a specific action or outcome the reader can find in the body.
- `friction` The opening shows a reader's obstacle, failure, cost or dilemma. A maxim or ambition alone does not qualify.
- `experience` The opening reports a concrete choice, episode or mistake by the author. Opinions, credentials and generic first-person statements do not qualify.
- `preview` The opening identifies a specific exercise, method, worked answer or result that the body supplies. A topic announcement alone does not qualify.
- `reframe` The body returns to the same situation with a different explanation and a concrete example or reason to prefer it.
- `analogy` The comparison maps at least two features or steps to explain the subject.
- `exercise` The reader can perform a specific task and see the result. General encouragement does not qualify.
- `callback` The ending returns explicitly to a distinctive opening image, scene, example or question and gives it new meaning. Repetition of the topic alone does not qualify.

A separate model reviewer checked the assessments of the 24 X Articles. We changed two codes. In [writing to learn](https://x.com/thedankoe/status/2077513202527773093), lines 12–16 describe a belief and a habit without a distinct episode or decision (`experience` 1 → 0). The [persuasion article](https://x.com/thedankoe/status/2073418764058825045) returns to its opening choice in the ending (`callback` 0 → 1). We kept `exercise` at 1 for the borderline [assessment example](https://x.com/thedankoe/status/2023779299367809063) because readers can calculate their own score.

| Posts with each feature | promise | friction | experience | preview | reframe | analogy | exercise | callback |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| All 30 reviewed | 10 | 29 | 7 | 5 | 29 | 24 | 28 | 6 |
| All 24 articles | 10 | 23 | 6 | 2 | 24 | 21 | 24 | 5 |
| Most bookmarks | 4 | 9 | 3 | 0 | 10 | 8 | 10 | 1 |
| Most likes | 4 | 9 | 4 | 1 | 10 | 8 | 10 | 2 |
| Middle | 3 | 10 | 2 | 1 | 10 | 9 | 10 | 3 |
| Middle among articles only | 4 | 10 | 3 | 2 | 10 | 9 | 10 | 3 |

## Check the results

Run this Python 3 check from `evidence/write-blog` to check group membership and reproduce the medians and feature counts. It uses only the standard library. The checks stop on an assertion failure. Compare the printed rows with the two numerical tables above.

```python
import json
from pathlib import Path
from statistics import median

rows = json.loads(Path("posts.json").read_text())
ids = {p["id"] for p in rows}
assert len(ids) == len(rows) == 31 and "2010751592346030461" not in ids
for p in rows:
    assert len(p["id"]) == 19 and p["id"].isdigit()
    assert p["url"] == "https://x.com/thedankoe/status/" + p["id"]
    for k in ("likes", "bookmarks"):
        assert round(1000 * p[k] / p["views"], 6) == p[k + "_per_1000_views"]

reviewed = [p for p in rows if p["reviewed"]]
articles = [p for p in rows if p["format"] == "article"]
assert len(articles) == 24 and len(reviewed) == 30
assert all(p["reviewed"] for p in articles)
reserve, = [p for p in rows if not p["reviewed"]]
assert reserve["id"] == "1870141634291110158"
assert all(reserve[k] is None for k in ("features", "locators", "rea_evidence_id"))
keys = "promise friction experience preview reframe analogy exercise callback".split()
for p in reviewed:
    assert set(p["features"]) == set(keys)
    assert set(p["features"].values()) <= {0, 1}
    assert set(p["locators"]) == {k for k in keys if p["features"][k]}
assert len({p["rea_evidence_id"] for p in reviewed}) == 30

def rank(pool, key):
    return sorted(pool, key=lambda p: (-p[key], p["id"]))

def compare(pool, scope):
    b, l = rank(pool, "bookmarks"), rank(pool, "likes")
    center = (len(pool) + 1) / 2
    def distance(p):
        return abs(b.index(p) + 1 - center) + abs(l.index(p) + 1 - center)
    middle = sorted(pool, key=lambda p: (distance(p), p["id"]))[:10]
    groups = dict(bookmarks=b[:10], likes=l[:10], middle=middle)
    for p in pool:
        assert p[scope + "_groups"] == [k for k, g in groups.items() if p in g]
    assert sum(p in l[:10] for p in b[:10]) == 9
    overlap = [sum(p in g for p in middle) for g in (b[:10], l[:10])]
    assert overlap == ([0, 0] if scope == "all" else [3, 3])
    assert sum(p in b[:10] or p in l[:10] for p in middle) == (0 if scope == "all" else 4)
    if scope == "all":
        assert all(p in articles for g in groups.values() for p in g)
        first = b[:10] + [p for p in l if p not in b[:10]][:10]
        rest = [p for p in pool if p not in first]
        def raw(p):
            return abs(p["likes"] - 7447) + abs(p["bookmarks"] - 15769)
        assert [median(p[k] for p in pool) for k in ("likes", "bookmarks")] == [7447, 15769]
        for measure in (raw, distance):
            last = sorted(rest, key=lambda p: (measure(p), p["id"]))[:10]
            assert all(p in reviewed for p in first + last)
    for name, g in groups.items():
        totals = [median(p[k] for p in g) for k in ("views", "likes", "bookmarks")]
        rates = [median(1000 * p[k] / p["views"] for p in g) for k in ("likes", "bookmarks")]
        print(scope, name, *totals, *(f"{r:.2f}" for r in rates))
    return groups

for scope, pool in (("all", rows), ("article", articles)):
    for name, g in compare(pool, scope).items():
        print(scope, name, *(sum(p["features"][k] for p in g) for k in keys))
for g in (reviewed, articles):
    print(len(g), *(sum(p["features"][k] for p in g) for k in keys))
```
