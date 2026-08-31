# Handoff — Content Recommendation Prototype

**Read this first if you are a new Claude session (or engineer) picking up this project with no prior context.**
Repo: `git@github.com-hoichoi:sayantan-guha/content-recommendation.git` — branch `main`, 14 tracked files.
Last major change: commit `b7c583f` — "Clean up repo for knowledge transfer: consolidate data, upgrade embedding model, remove retired code."

---

## 1. What this is

A prototype personalized recommendation engine for Hoichoi (Bengali OTT platform). It is one independently-explored slice of a larger, company-wide "Recommendation Engine" blueprint — not the full scope, just the part that got hands-on validation against real catalog and watch-history data over about one month.

The prototype is **working end-to-end**: a scoring model, an offline evaluation harness, a FastAPI backend, and a Streamlit demo UI, all runnable from a clean clone in a few minutes.

## 2. Repo layout (all 14 files)

```
content_recommendation/
├── README.md                          start here for run commands
├── docs/
│   └── APPROACH.md                    THE technical reference — read before touching recommender.py
├── src/
│   ├── recommender.py                 production model: three-tier scoring + slate reorders
│   ├── eval_recommender.py            evaluation harness (Hit@K, NDCG, MRR, cold-start exposure)
│   ├── gen_synopsis_embeddings.py     offline: regenerate the synopsis embedding column
│   └── migrate_to_parquet.py          offline: how data/*.parquet was built from raw sources
├── backend/
│   └── app.py                         FastAPI service — fits the model once, serves it as JSON
├── ui/
│   ├── app.py                         Streamlit sample UI
│   ├── common.py
│   └── pages/1_All_Recommendations.py
├── .streamlit/config.toml
└── data/
    ├── content.parquet                 one row per title (775 titles) — metadata, tags, synopsis embedding
    └── watch_history.parquet           one row per (user, title) watch event
```

There is nothing else. Retired pipeline scripts, one-off experiment scripts, and superseded docs were deleted deliberately during hand-off cleanup — don't go looking for them, and don't recreate that clutter. If you need the history anyway, it's in git log, not in the working tree.

## 3. Get running (5 minutes)

```bash
git clone git@github.com-hoichoi:sayantan-guha/content-recommendation.git
cd content-recommendation/content_recommendation
pip install -r requirements.txt

# sanity check the model loads and evaluate it
python3 src/eval_recommender.py
```

Expected output (current validated numbers — if yours differ, something changed; find out why before building on top of it):

```
[WARM-ITEM RECOVERY] n_eval=748 mean_rank=49.5 hit10=0.386 hit20=0.515 ndcg10=0.243 ndcg20=0.275 mrr=0.217
[COLD-START EXPOSURE] n_users=500 with_fallback=100.0% without_fallback=0.0%
```

Run the live demo:

```bash
cd backend && uvicorn app:app --port 8000 &
cd ../ui && streamlit run app.py
```

Backend: `http://localhost:8000` (`/health`, `/users`, `/users/{uid}/recommendations`). UI: `http://localhost:8501`, pick a viewer, see their slate.

## 4. The model (read `docs/APPROACH.md` for full depth — this is the summary)

Three scoring tiers, tried in priority order per user, **never blended** (blending was tried, made results worse):

1. **Item-item collaborative filtering (primary)** — any user with ≥1 qualified watched title. Cosine similarity over a binary user-item watch matrix. `Hit@10 29.6%, Hit@20 39.8%` alone — dominates every other tier by a wide margin.
2. **Content-similarity cold-start fallback** — titles with <5 distinct viewers have no reliable CF signal, so they're scored by cosine similarity to the user's taste profile over a content vector (genre + storyline/tone tags + era + maturity + synopsis embedding). Reserves ~10% of every slate. A director/actor overlap boost applies **only here** (roughly doubles this tier's own Hit@10/20 — the same boost applied to CF makes CF *worse*, so don't move it there).
3. **Popularity fallback** — zero watch history → raw popularity ranking.

Two post-hoc slate reorders run after scoring, without touching the scores: a movie/series **type quota** and a release-**era quota**, both matched to the user's own watch-history proportions.

**Content vector weights** (five blocks, concatenated, clustered K=8):

| Block | Column | Weight |
|---|---|---|
| Genre | `genre_normalized` | 3.0 |
| Storyline tags | `storyline_tags` | 3.0 |
| Tone tags | `overall_tone_tags` | 2.0 |
| Era | `era_bucket` | 1.0 |
| Maturity tags | `maturity_tags` | 1.0 |
| Synopsis embedding | `synopsis_embedding` (1024-dim) | 20.0 |

**Synopsis embedding model**: `intfloat/multilingual-e5-large`, chosen after comparing 4 candidates (this, `multilingual-e5-base`, the original `paraphrase-multilingual-MiniLM-L12-v2`, a Bengali-specific fine-tune) — e5-large won on every metric at weight 20. **Requires a `"passage: "` prefix on every input string** — not optional, part of the model's training scheme, dropping it degrades quality. Regenerate with `python3 src/gen_synopsis_embeddings.py` (needs `pip install sentence-transformers`, not a serving dependency).

## 5. Data

- **`data/content.parquet`** — 775 titles (~472 movies, ~303 series). Includes `episode_content_ids` (episode IDs belonging to a series row).
- **`data/watch_history.parquet`** — one row per (user, title) watch event.
- **Watch-completion threshold**: a watch counts as "qualified" (used for CF and eval) if `seconds_watched / content_run_length_secs ≥ 0.6`. Validated empirically (+8.8pp Hit@10 vs. no threshold). **Not** bucketed by content type yet — likely miscalibrated for movies vs. series specifically. Good first thing to revisit.
- **Known join pitfall** (if you ever rebuild these files from raw sources): episode-linkage source data is *episode-level*, the catalog is *catalog-level* — a naive join on `content_id` between them silently matches almost nothing. Fix is to attach each series' episode list to that series' own catalog row, not join by ID equality. See comments in `src/migrate_to_parquet.py` before touching this again.

## 6. Rejected approaches — tried, with numbers, don't re-try without new evidence

| Approach | Result | Verdict |
|---|---|---|
| Audience clustering (original design) | Strictly beaten by CF on every metric | Retired |
| K-tuning the cluster model (16 combos) | All within noise band — architecture was the ceiling, not K | Abandoned with clustering |
| Blending CF + content + popularity into one formula | Diluted CF's signal, worse every time | Rejected |
| Era-match boost inside the CF score | Hit@10 45.6%→43.9% at weight 1.0; pre-2020s Hit@10 51.2%→19.7% | Rejected — use the post-hoc era quota instead |
| Creator (director/actor) overlap boost on CF | Hit@10 45.6%→33.3% at strength 0.5 | Rejected on CF — kept on content-similarity fallback only |
| Recency weighting (3 variants: decayed on cluster model, decayed on CF, K-most-recent-only on CF) | No benefit or harmful; 3-most-recent-only dropped Hit@10 to 30.9% | Rejected, all 3 variants |
| Minimum-watch-count gate before trusting CF | CF beat content-similarity at every watch-count bucket, incl. 1-watch users | Rejected — no gate |
| Device / platform / time-of-day as features (4 encodings incl. two-tower embeddings) | No measurable lift in any encoding, checked with 5-seed robustness passes | Rejected — columns kept in data, unused by the model |

## 7. Known gaps — not built, no shortcut in this repo

- No eligibility/rights layer (no geo, rights-window, or maturity filtering — assumes input catalog is already playable).
- No calibrated multi-objective ranking (one score per tier; no separate "will click" vs. "will finish" predictors).
- No diversity/catalogue-health measurement — every number here is relevance-only (Hit@K/NDCG/MRR).
- No online experimentation — everything is offline leave-one-out eval; no live serving path or A/B capability.

## 8. If you are a new Claude session continuing this

1. Read `docs/APPROACH.md` in full before changing `src/recommender.py` — it has the same content as this file in more depth, plus full methodology for each number above.
2. Re-run `python3 src/eval_recommender.py` immediately after cloning, before any change, to get a fresh known-good baseline on your machine.
3. Re-run it again after every change you make. Compare against the numbers in Section 3 above. A regression on any metric means investigate before proceeding, not average it away.
4. Don't re-test anything in the Section 6 rejected-approaches table without a genuinely new idea or new data — those results are settled.
5. The two biggest missing pieces before any production conversation are the eligibility/rights layer and online experimentation (Section 7) — not further offline tuning of the existing model.
6. For the broader company-wide scope this prototype is one slice of, ask the team for the "Recommendation Engine Blueprint" document (uploaded separately, not stored in this repo) to see which other items still need owners.

---
*This file is the fast-start companion to `docs/APPROACH.md`. If they ever disagree, `docs/APPROACH.md` is the source of truth — update this file to match, not the other way round.*
