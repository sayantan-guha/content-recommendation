# content_recommendation

> 📍 **New here / picking this up?** Start with **[HANDOFF.md](HANDOFF.md)** —
> a fast-start reference with the repo layout, run commands, model summary,
> validated baseline numbers, and everything already tried and rejected (with
> numbers), written so anyone — including a new Claude session — can continue
> this with no prior context. There's also an interactive version:
> [Recommendation Engine Handoff (artifact)](https://claude.ai/code/artifact/8d1e8bf2-48ae-4312-a20c-e2003fae23fe).

A content recommendation prototype for Hoichoi. Users are recommended
titles primarily via item-item collaborative filtering ("users who watched
X also watched Y"), with content-similarity (genre/tag/synopsis-embedding
based) and popularity as fallback tiers for cold-start titles and users —
validated end-to-end against held-out real watch history.

See [docs/APPROACH.md](docs/APPROACH.md) for the full technical writeup:
the scoring tiers, the content vector and embedding model, validated
results, and a list of approaches that were tried and rejected (with
numbers) so they aren't re-tried without new evidence.

## Project layout

```
content_recommendation/
├── README.md
├── HANDOFF.md               ⭐ start here — fast-start reference for continuing this
├── docs/
│   └── APPROACH.md          the technical reference — read this first
├── src/
│   ├── recommender.py       production model: three-tier scoring + slate reorders
│   ├── eval_recommender.py  evaluation harness (Hit@K, NDCG, MRR, cold-start exposure)
│   ├── gen_synopsis_embeddings.py   offline: regenerate the synopsis embedding column
│   └── migrate_to_parquet.py        offline: how data/*.parquet was built from raw sources
├── backend/
│   └── app.py               FastAPI service — fits the model once, serves it as JSON
├── ui/
│   └── app.py                Streamlit sample UI
├── .streamlit/               Streamlit theme config
└── data/
    ├── content.parquet       one row per title — metadata, tags, synopsis embedding
    └── watch_history.parquet one row per (user, title) watch event
```

`data/*.parquet` are the only two data files the model reads — see
docs/APPROACH.md for their schemas and how they were built.

## Running the sample UI

Two services: a FastAPI backend that fits the model once, and a Streamlit
frontend that renders it.

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start the backend (fits the model at startup — takes a few seconds)
cd content_recommendation/backend
uvicorn app:app --port 8000

# 3. In a second terminal, start the UI
cd content_recommendation
streamlit run ui/app.py
```

- Backend: http://localhost:8000 (`/health`, `/users`, `/users/{uid}/history`, `/users/{uid}/recommendations`)
- UI: http://localhost:8501 — pick a viewer from the dropdown to see their top recommendations

The UI points at `http://localhost:8000` by default; override with the
`HC_RECS_API` environment variable if the backend runs elsewhere.

## Regenerating the synopsis embedding

Only needed if the catalog's synopsis text changes. Requires
`pip install sentence-transformers` (not a production dependency —
`backend`/`ui` never need it):

```bash
python3 src/gen_synopsis_embeddings.py
```

## Evaluating the model

```bash
python3 src/eval_recommender.py
```

Runs the leave-one-out recovery test plus the cold-start exposure check;
see docs/APPROACH.md for what the current numbers are and mean.
