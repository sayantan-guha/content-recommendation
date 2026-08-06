"""
Offline, one-time (re-run only when the catalog's synopsis text changes)
generation of a multilingual sentence-transformer embedding per title's
synopsis_text, cached to data/ so the production recommender never needs
torch/sentence-transformers at serving time -- it just loads the cached
.npy + content_id mapping.

Model: paraphrase-multilingual-MiniLM-L12-v2 (384-dim) -- chosen over an
English-only model since these synopses are mostly Bengali.

See docs/ (or ask) for the synopsis-embedding experiment that validated
this: adding this block to the content model's feature mix improved the
content-based-tier (1-4 watched titles) LOO eval by Hit@10 +1.3pp,
Hit@20 +2.0pp at weight=6.0 vs the discrete-tag-only baseline, averaged
over 5 seeds.

Requires: pip install sentence-transformers (NOT a production dependency --
only needed to run this script)

Run: python3 src/gen_synopsis_embeddings.py
"""
import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer

DATA = "data"

content = pd.read_csv(f"{DATA}/content_features_full_tagged.csv")
synopsis = content["synopsis_text"].fillna("").astype(str).tolist()
print(f"encoding {len(synopsis)} synopses...")

model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
embeddings = model.encode(synopsis, show_progress_bar=True, batch_size=32).astype(np.float32)
print("embeddings shape:", embeddings.shape)

np.save(f"{DATA}/synopsis_embeddings.npy", embeddings)
content[["content_id"]].to_csv(f"{DATA}/synopsis_embeddings_content_ids.csv", index=False)
print(f"saved to {DATA}/synopsis_embeddings.npy + {DATA}/synopsis_embeddings_content_ids.csv")
