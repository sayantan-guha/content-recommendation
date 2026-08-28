"""
Offline, one-time (re-run only when the catalog's synopsis text changes)
generation of a multilingual sentence-transformer embedding per title's
synopsis_text. Reads and writes data/content.parquet directly -- the
embedding is stored as a native array column (synopsis_embedding) alongside
the rest of the catalog, so there's no separate embeddings file to keep in
sync. Production (recommender.py) never needs torch/sentence-transformers
at serving time, only to regenerate this column offline.

Model: intfloat/multilingual-e5-large (1024-dim) -- picked after comparing
4 candidate models head-to-head (paraphrase-multilingual-MiniLM-L12-v2,
multilingual-e5-base, multilingual-e5-large, and a Bengali-specific
fine-tune). e5-large won on every metric at weight=20: Hit@10 +2.3pp,
Hit@20 +3.6pp, NDCG@10 0.091, NDCG@20 0.109, MRR 0.066 over the
discrete-tag-only baseline (content-based-tier LOO eval, 5 seeds), vs the
original MiniLM choice's own best of Hit@10 +1.3pp / Hit@20 +2.0pp at
weight=6. See docs/SYNOPSIS_EMBEDDING_MODEL_COMPARISON.md for the full
methodology and results table.

IMPORTANT: e5 models require a "passage: " prefix on every input text (part
of their training scheme -- see the model card) -- this is NOT optional,
omitting it measurably hurts embedding quality. If you swap models again,
check whether the replacement has a similar convention before dropping this.

Requires: pip install sentence-transformers (NOT a production dependency --
only needed to run this script)

Run: python3 src/gen_synopsis_embeddings.py
"""
import pandas as pd
from sentence_transformers import SentenceTransformer

DATA = "data"

content = pd.read_parquet(f"{DATA}/content.parquet")
synopsis = content["synopsis_text"].fillna("").astype(str).tolist()
texts = [f"passage: {s}" for s in synopsis]
print(f"encoding {len(texts)} synopses...")

model = SentenceTransformer("intfloat/multilingual-e5-large")
embeddings = model.encode(texts, show_progress_bar=True, batch_size=16)

content["synopsis_embedding"] = list(embeddings)
content.to_parquet(f"{DATA}/content.parquet", index=False)
print(f"updated synopsis_embedding column ({embeddings.shape[1]}-dim) in {DATA}/content.parquet")
