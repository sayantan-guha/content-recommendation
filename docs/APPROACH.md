# Approach

The production model in `src/recommender.py`, in one pass. This is the only
technical doc in the repo — it replaces several superseded documents (the
original audience-clustering design, retired taxonomy variants, a live
PostHog schema reference) that described earlier or rejected approaches.
Their history is still in git if it's ever needed; it isn't needed to run
or understand what's here today.

## The model: three tiers, in priority order

For a given user, candidates are scored by whichever tier has signal for
them — never blended together (blending was tried and made things worse,
see "Rejected approaches" below):

1. **Item-item collaborative filtering (primary)** — for any user with ≥1
   watched eligible title, score candidates by summed cosine similarity to
   everything they've watched, over a binary user-item watch matrix.
2. **Content-similarity cold-start fallback** — titles with fewer than 5
   distinct viewers have no reliable CF signal for anyone, so they're
   scored instead by cosine similarity between the user's taste profile and
   the title's content vector (genre + storyline/tone tags + era + maturity
   + a synopsis embedding, see below). Reserves ~10% of every slate so
   low-data titles can still surface. A director/actor overlap boost is
   applied here specifically (not to CF) — it roughly doubles this tier's
   own Hit@10/20.
3. **Popularity fallback** — for a user with zero watch history, candidates
   are ranked by raw popularity.

On top of whichever tier produced the ranked list, two post-hoc slate
reorders run (never touching the underlying score):
- **Movie/series type quota** — the final slate's movie/series split
  matches the user's own watch-history proportions.
- **Era quota** — the final slate's release-era mix matches the user's own
  watch-history era mix, so a user who mostly watches 1990s/2000s titles
  doesn't get buried under the catalog's 2020s-heavy bulk.

## The content vector

Five weighted blocks, concatenated and clustered (K=8) into a soft mixture
per title:

| Block | Source | Weight |
|---|---|---|
| Genre | `genre_normalized`, one-hot | 3.0 |
| Storyline tags | `storyline_tags`, multi-hot | 3.0 |
| Tone tags | `overall_tone_tags`, multi-hot | 2.0 |
| Era | `era_bucket`, one-hot | 1.0 |
| Maturity tags | `maturity_tags`, multi-hot | 1.0 |
| Synopsis embedding | `synopsis_embedding`, dense vector | 20.0 |

**Synopsis embedding model**: `intfloat/multilingual-e5-large` (1024-dim —
multilingual since synopses are mostly Bengali), generated offline by
`src/gen_synopsis_embeddings.py` and stored directly as a column on
`data/content.parquet`. Chosen after comparing 4 candidates (this model,
`multilingual-e5-base`, the original `paraphrase-multilingual-MiniLM-L12-v2`,
and a Bengali-specific fine-tune) with a per-model weight sweep, evaluated
on the content-based-tier (1-4-watched-titles) leave-one-out recovery task
— the only tier this vector affects, since CF-tier users never look at it.
e5-large at weight=20 won on every metric: Hit@10 +2.3pp, Hit@20 +3.6pp,
NDCG@10 0.091, NDCG@20 0.109, MRR 0.066 over the discrete-tag-only baseline,
averaged over 5 seeds. Serving never needs the embedding model itself —
only `src/gen_synopsis_embeddings.py` does, offline, when synopsis text
changes.

## Data

Two files, everything the model reads:

- **`data/content.parquet`** — one row per title (775 titles: ~472 movies,
  ~303 series). Content metadata, tags, an `episode_content_ids` column
  (the list of episode `content_id`s belonging to a series row — this is
  how episode-to-series linkage is represented; see the caution below), and
  the `synopsis_embedding` column above.
- **`data/watch_history.parquet`** — one row per (user, title) watch event:
  `user_id`, `content_id`, `content_type`, `seconds_watched`,
  `content_run_length_secs`, `created_at`, plus `device_type`/`platform`/
  `time_of_day` (present but not currently used by the model — tested, see
  "Rejected approaches").

Both were consolidated from a larger set of raw CSVs by
`src/migrate_to_parquet.py` (kept for provenance/reproducibility, not part
of the serving path). **Caution baked into that script from a real
incident**: the episode-linkage source data is *episode-level*
(one row per episode), while the content catalog is *catalog-level* (one
row per movie or per series-as-a-whole) — a different population of IDs. A
direct join on `content_id` between the two silently matches almost
nothing. The fix is to attach each series' episode list to *that series'
own row*, not to join by ID equality. If you ever rebuild these files from
raw sources again, re-read that script's comments before changing the join.

## Watch-completion threshold

A watch counts as "qualified" (used for CF and evaluation) if
`seconds_watched / content_run_length_secs ≥ 0.6`. This single flat
threshold was validated empirically (+8.8pp Hit@10, +10.7pp Hit@20 vs. no
threshold, on a 500-user sample) but is **not** bucketed by content type —
movies and series have very different natural completion rates, so this
cutoff is likely miscalibrated in one direction or the other depending on
content type. Worth revisiting if evaluation numbers ever look off for one
content type specifically.

## Validated results (current model)

Full-population evaluation (`src/eval_recommender.py`, leave-one-out on
watched titles with ≥5 viewers, 748 eval users):

| Metric | Value |
|---|---|
| Hit@10 | 38.6% |
| Hit@20 | 51.5% |
| NDCG@10 | 0.243 |
| NDCG@20 | 0.275 |
| MRR | 0.217 |
| Mean rank | 49.5 |
| Cold-start exposure (fallback on) | 100% of sampled users see a low-data title |

Collaborative filtering dominates content-only scoring by a wide margin —
this is why CF is the primary tier and content-similarity is a fallback,
not the other way round:

| Model | Hit@10 | Hit@20 |
|---|---|---|
| Popularity baseline | 16.8% | 25.8% |
| Content/cluster-based scoring alone | 18.4% | 27.7% |
| **Item-item CF** | **29.6%** | **39.8%** |

## Rejected approaches (tried, with numbers, don't re-try without new evidence)

- **Blending scores across tiers** (e.g. CF + content + popularity in one
  formula) instead of a strict tiered fallback — diluted CF's sharper
  signal, made results worse every time it was tried.
- **Boosting CF scores by an era-match prior** (instead of the post-hoc era
  quota reorder) — monotonically worse the harder it was applied; at boost
  weight 1.0, overall Hit@10 fell 45.6%→43.9%, and Hit@10 on pre-2020s
  held-out titles specifically collapsed 51.2%→19.7%.
- **Creator (director/actor) overlap boost on CF** — monotonically worse
  (Hit@10 45.6%→33.3% at strength 0.5). Only helps on the content-similarity
  cold-start fallback, where it's actually applied.
- **Watch-history recency weighting**, tried three separate ways (decayed
  timestamp weighting on the cluster model, the same on CF, and restricting
  CF to only the K most-recent watches) — no benefit or actively harmful in
  every variant; restricting to only the 3 most recent watches dropped
  Hit@10 from 43.9% to 30.9%.
- **A minimum-watch-count threshold before trusting CF** — tested explicitly
  and removed; CF beats content-similarity at every watch-count bucket,
  including users with just 1 remaining watched title.
- **Device / platform / time-of-day as model features** — tested across
  four increasingly granular encodings (per-user aggregate, real per-event
  data, per-row, and a learned two-tower embedding variant), each checked
  with a 5-seed robustness pass after an initial single-seed result looked
  positive and turned out to be noise. Consistent result: no measurable
  lift. The columns remain in `watch_history.parquet` (harmless) but
  nothing in `recommender.py` reads them.
- **K-tuning** (cluster count for the retired cluster-based model) — swept
  16 combinations, all landed within a band narrower than the sampling
  noise at that eval size. Not the bottleneck; the cluster *architecture*
  was, which CF replaced entirely.

## Known gaps (not built, no shortcut exists in this repo)

- **No eligibility/rights layer.** The model assumes its input catalog is
  already playable — no geo, rights-window, or maturity filtering.
- **No calibrated multi-objective ranking.** One score per tier; no
  separate calibrated predictors for "will they click" vs. "will they
  finish" combined by an explicit formula.
- **No catalogue-health / diversity measurement.** Every evaluation number
  above is relevance-only (Hit@K, NDCG, MRR). Whether the type/era quotas
  help or hurt exposure concentration has never been measured.
- **No online experimentation.** Every result here is offline leave-one-out
  evaluation; there is no live serving path or A/B capability.
