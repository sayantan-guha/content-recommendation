"""One-off: generate and cache sentence-transformer embeddings for every
title's synopsis_text, so the experiment script doesn't reload the model
each run. Multilingual model since synopses are mostly Bengali."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import recommender as rec

content = pd.read_csv(f"{rec.DATA}/content_features_full_tagged.csv")
content = content[~content["title_english"].str.contains(r"\(Hindi\)", case=False, na=False, regex=True)]
content = content.reset_index(drop=True)

synopsis = content["synopsis_text"].fillna("").astype(str).tolist()
print(f"encoding {len(synopsis)} synopses...")

model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
embeddings = model.encode(synopsis, show_progress_bar=True, batch_size=32)
print("embeddings shape:", embeddings.shape)

np.save("/tmp/synopsis_embeddings.npy", embeddings)
content[["content_id"]].to_csv("/tmp/synopsis_embeddings_content_ids.csv", index=False)
print("saved to /tmp/synopsis_embeddings.npy")
