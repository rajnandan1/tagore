# What X's For You code says about a draft

This review covers [xai-org/x-algorithm at `303c941`](https://github.com/xai-org/x-algorithm/tree/303c941ad2758d42e51c1224782d25782e9dcdb6). It describes the public defaults for For You. X [runs experiments and omits some rules and classifier prompts](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/README.md#experiments-and-configuration). For a claim about current behavior, check the corresponding code and defaults on the latest revision. If you cannot, date the claim to this revision.

## Who can see the post?

[Home Mixer](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/candidate_pipeline/phoenix_candidate_pipeline.rs#L434-L445) collects posts for the feed. Among its [sources](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/README.md#candidate-sources), Thunder supplies posts from accounts the reader follows. Phoenix and SimClusters can find posts from other accounts.

By default, the [reply filter](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/filters/oon_retweet_reply_filter.rs#L10-L29) drops replies and reposts from accounts the viewer does not follow. A [switch for Phoenix replies](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/params/param.rs#L73-L84) can allow an exception. After selection, a [conversation filter](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/filters/dedup_conversation_filter.rs#L9-L49) keeps the highest-scoring post for each conversation it identifies.

**Draft choice.** Give a new reader enough context in the first post. A thread can explain the method. A crucial exception belongs with the claim.

## What does the score mean?

Phoenix [predicts actions for each viewer](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/README.md#scoring-and-ranking). A weight tells the scorer how much to multiply a prediction by. The [weighted sum](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/xai-value-model/scoring.rs#L132-L273) is one stage in ranking. These [default weights](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/params.rs#L4-L192) apply to probabilities, except for the two time estimates.

| Prediction | Weight |
| --- | ---: |
| Copy the post link | 20 |
| Quote the post | 7 |
| Reply, base weight | 5 |
| Send by direct message | 5 |
| Follow the author | 4 |
| Share | 2.118 |
| Repost | 1 |
| Like | 0.708 |
| Time after opening the post | 0.385 |
| Open the post | 0.274 |
| Open a link in the post | 0.2 |
| Pause on the post | 0.05 |
| Expand a photo | 0.05 |
| Time on the post in the feed | 0.0075 |
| Report | -234 |
| Not interested | -61.8 |
| Mute the author | -58.8 |
| Block the author | -31.2 |

For example, a 1% predicted chance of a copied link contributes 0.20. A 30% predicted chance of a like contributes 0.2124. These probabilities are hypothetical. The weights give no exchange rate between actual copies and likes.

The [reply weight](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/xai-value-model/weights.rs#L142-L149) rises from 5 to 20 with the [default increase of 15](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/params.rs#L235-L240) when [the viewer and author follow each other and the post is neither a reply nor a repost](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/xai-value-model/inputs.rs#L21-L24).

For accounts the viewer does not follow, the [default multiplier is 0.75](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/params.rs#L295-L306). The [scorer can choose a different value](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/scoring/value_model.rs#L152-L190), for example on a topic request. This does not predict a percentage change in views.

Opening an external link and copying the post link are separate actions. Neither weight proves that including a URL increases or reduces reach. A separate [negative sentiment adjustment](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/params.rs#L453-L458) defaults to off. Readers can still mute or report a post.

**Draft choice.** Give a reader something worth passing on. Show enough of the reasoning for someone to check it. Use a link when it adds value. The code cannot tell you the best opening, hashtag count or post length.

## What about requests for engagement?

X's [label writer](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/grox/flows/ptos/task_write_safety_post_annotations_result_sink.py#L236-L286) can mark a post for promoting an action. Home Mixer [reads the labels](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/scorers/vm_ranker_engagement_labels.rs#L10-L35) for a [limited set of posts](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/scorers/vm_ranker.rs#L184-L225). When the ranker receives them and [exclusions are enabled](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/params.rs#L387-L398), it [removes specific predictions](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/scoring/value_model.rs#L192-L248).

| Classification | What this path can omit |
| --- | --- |
| Promotes replies | The label writer sets both reply and click labels. The ranker omits replies, post opens and time after opening. |
| Promotes clicks | Post opens and time after opening. The separate link-open prediction remains. |
| Promotes shares | Shares, shares by direct message and copies of the post link. |

The writer also assigns `SpamHighRecall` for engagement bait, engagement farming and share promotion. [Home recommendations](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/visibility-filtering/rules/levels.rs#L421-L454) use a [rule that can exclude these posts for non-followers](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/visibility-filtering/rules/levels.rs#L209-L214).

**Draft choice.** Replace “Reply GUIDE for the checklist” with a useful check and a direct link to the rest. A question can invite a specific experience. The code does not establish which phrases trigger a label.

## How often should the author post?

The [age filter](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/filters/age_filter.rs#L17-L29) in [this pipeline](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/candidate_pipeline/phoenix_candidate_pipeline.rs#L484-L495) uses a [48-hour limit](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/params/config.rs#L42). It does not guarantee exposure for 48 hours.

Another rule can [raise the score of one eligible post](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/scorers/author_cold_start.rs#L337-L389). The [defaults](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/params/param.rs#L779-L822) allow posts up to two hours old with fewer than 200 home views. The [author limit](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/scorers/author_cold_start.rs#L240-L245) is 50,000 followers. Replies and reposts do not qualify. Other checks include rank, language when available and experiment group. Eligibility does not guarantee a position.

[Author diversity](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/xai-value-model/scoring.rs#L393-L414) counts higher-ranked posts from the same author in one batch. With the [published settings](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/params.rs#L259-L276), the [multiplier](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/xai-value-model/scoring.rs#L455-L482) for the second post is 0.625. A [duplicate check](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/scoring/content_dedup.rs#L14-L115) can remove lower-ranked posts that share media or quote the same post.

**Draft choice.** Treat alternative drafts as choices. Use the strongest one. These checks establish no universal interval or best hour to post.
