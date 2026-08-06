"""
Offline, one-time (re-run only when the catalog's synopsis text changes)
generation of a multilingual sentence-transformer embedding per title's
synopsis_text. Reads and writes data/content.parquet directly -- the
embedding is stored as a native array column (synopsis_embedding) alongside
the rest of the catalog, so there's no separate embeddings file to keep in
sync. Production (recommender.py) never needs torch/sentence-transformers
at serving time, only to regenerate this column offline.

Model: paraphrase-multilingual-MiniLM-L12-v2 (384-dim) -- chosen over an
English-only model since these synopses are mostly Bengali. (A 4-model
comparison including multilingual-e5-large is documented on the
synopsis-embedding-e5-large branch/PR, not yet merged -- see
docs/SYNOPSIS_EMBEDDING_MODEL_COMPARISON.md there for why.)

See src/experiments/synopsis_embedding_experiment.py for the experiment that
validated adding this block at all: it improved the content-based-tier
(1-4 watched titles) LOO eval by Hit@10 +1.3pp, Hit@20 +2.0pp at weight=6.0
vs the discrete-tag-only baseline, averaged over 5 seeds.

Requires: pip install sentence-transformers (NOT a production dependency --
only needed to run this script)

Run: python3 src/gen_synopsis_embeddings.py
"""
import pandas as pd
from sentence_transformers import SentenceTransformer

DATA = "data"

content = pd.read_parquet(f"{DATA}/content.parquet")
synopsis = content["synopsis_text"].fillna("").astype(str).tolist()
print(f"encoding {len(synopsis)} synopses...")

model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
embeddings = model.encode(synopsis, show_progress_bar=True, batch_size=32)

content["synopsis_embedding"] = list(embeddings)
content.to_parquet(f"{DATA}/content.parquet", index=False)
print(f"updated synopsis_embedding column ({embeddings.shape[1]}-dim) in {DATA}/content.parquet")
