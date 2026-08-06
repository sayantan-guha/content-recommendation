"""
One-time migration: consolidates the 5 files recommender.py (and the two
reference pipelines, pipeline_item_cf.py / pipeline_full_catalog.py) actually
read into 2 Parquet files:

  data/content.parquet       <- content_features_full_tagged.csv
                                 + structured_linkage_full.csv (joined in as
                                   series_id/season_id/season_number/
                                   episode_number columns)
                                 + synopsis_embeddings.npy (joined in as a
                                   native array column -- Parquet supports
                                   list/array types, unlike CSV)

  data/watch_history.parquet <- user_watch_completion_sample_1100.csv,
                                 same columns, just a faster/typed format

Run once: python3 src/migrate_to_parquet.py
Then re-run eval_recommender.py to confirm identical results before removing
the old CSV/npy files.

This is a ONE-TIME migration script, not part of the ongoing pipeline --
after data/content.parquet exists, src/gen_synopsis_embeddings.py reads and
writes it directly (the synopsis_embedding column lives inside the parquet
file now, no separate .npy to keep in sync). Only re-run this script if you
need to rebuild content.parquet from scratch from the original CSVs.
"""
import pandas as pd
import numpy as np

DATA = "data"

print("Loading content_features_full_tagged.csv...")
content = pd.read_csv(f"{DATA}/content_features_full_tagged.csv")

print("Loading structured_linkage_full.csv...")
struct = pd.read_csv(f"{DATA}/structured_linkage_full.csv").dropna(subset=["series_id"])
# IMPORTANT: structured_linkage_full.csv is EPISODE-level (2740 rows, keyed
# by each episode's own content_id, with series_id pointing to the parent
# show) -- a completely different population of content_ids than
# content_features_full_tagged.csv's 775 catalog-level rows (movies + shows
# as single entries, not one row per episode). Joining the two directly on
# content_id (as an earlier version of this script did) matches almost
# nothing and silently loses the whole episode->series mapping.
#
# The correct home for this data is on the SERIES row itself: each show's
# row gets an "episode_content_ids" column listing every episode content_id
# that belongs to it (recommender.py explodes this back into the same
# episode_id -> series_id lookup dict structured_linkage_full.csv used to
# provide via a separate read).
episodes_by_series = struct.groupby("series_id")["content_id"].apply(list)
content["episode_content_ids"] = content["content_id"].map(episodes_by_series)
content["episode_content_ids"] = content["episode_content_ids"].apply(
    lambda x: x if isinstance(x, list) else []
)
n_series_with_episodes = (content["episode_content_ids"].apply(len) > 0).sum()
n_episodes_total = sum(content["episode_content_ids"].apply(len))
print(f"attached episode lists to {n_series_with_episodes} series rows, {n_episodes_total} episodes total "
      f"(structured_linkage_full.csv had {len(struct)} episode rows -- should match)")

print("Loading synopsis_embeddings.npy + content_ids...")
emb = np.load(f"{DATA}/synopsis_embeddings.npy")
emb_ids = pd.read_csv(f"{DATA}/synopsis_embeddings_content_ids.csv")["content_id"].tolist()
id_to_row = {cid: i for i, cid in enumerate(emb_ids)}
# Parquet stores this as a proper list<float32> column -- no serialization
# hack needed, and it round-trips through pandas as a column of numpy arrays.
content["synopsis_embedding"] = [
    emb[id_to_row[cid]].tolist() if cid in id_to_row else None
    for cid in content["content_id"]
]
missing = content["synopsis_embedding"].isna().sum()
if missing:
    print(f"WARNING: {missing} content_ids have no synopsis embedding (unexpected -- investigate before proceeding)")

content.to_parquet(f"{DATA}/content.parquet", index=False)
print(f"wrote {DATA}/content.parquet: {len(content)} rows, {len(content.columns)} columns")

print("\nLoading user_watch_completion_sample_1100.csv...")
watch = pd.read_csv(f"{DATA}/user_watch_completion_sample_1100.csv")
watch.to_parquet(f"{DATA}/watch_history.parquet", index=False)
print(f"wrote {DATA}/watch_history.parquet: {len(watch)} rows, {len(watch.columns)} columns")

print("\nDone. Files consolidated: content_features_full_tagged.csv + structured_linkage_full.csv "
      "+ synopsis_embeddings.npy + synopsis_embeddings_content_ids.csv -> data/content.parquet")
print("user_watch_completion_sample_1100.csv -> data/watch_history.parquet")
