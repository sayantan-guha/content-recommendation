"""
Sweeps SYNOPSIS_WEIGHT (how strongly the synopsis embedding block is weighted
relative to genre=3.0/storyline=3.0/tone=2.0/era=1.0/maturity=1.0) to find the
best-performing weight, averaged over 5 LOO seeds for stability -- following
up on synopsis_embedding_experiment.py's baseline result at weight=2.0
(Hit@20 +1.2pp over tags-only, consistent across seeds).

Run: python3 src/experiments/gen_synopsis_embeddings.py   (once, if not already done)
     python3 src/experiments/synopsis_weight_sweep.py
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import recommender as rec
from synopsis_embedding_experiment import build_model, eval_content_tier

WEIGHTS = [0.5, 1.0, 2.0, 3.0, 4.0, 6.0]
SEEDS = [13, 1, 2, 3, 4]

if __name__ == "__main__":
    print("Building baseline (tags-only) model...")
    model_base = build_model(include_synopsis=False)
    audience_base = rec.load_audience_model(model_base)
    base_results = [eval_content_tier(model_base, audience_base, seed=s) for s in SEEDS]
    base_h10 = np.mean([r["hit10"] for r in base_results])
    base_h20 = np.mean([r["hit20"] for r in base_results])
    print(f"baseline: Hit@10 {base_h10:.1%}, Hit@20 {base_h20:.1%}\n")

    print(f"{'Weight':>8}{'Hit@10':>12}{'Hit@20':>12}{'NDCG@10':>12}{'NDCG@20':>12}{'MRR':>10}{'  Delta H@10':>14}{'  Delta H@20':>14}")
    results_by_weight = {}
    for w in WEIGHTS:
        model = build_model(include_synopsis=True, synopsis_weight=w)
        audience = rec.load_audience_model(model)
        results = [eval_content_tier(model, audience, seed=s) for s in SEEDS]
        results_by_weight[w] = results

        h10 = np.array([r["hit10"] for r in results])
        h20 = np.array([r["hit20"] for r in results])
        n10 = np.array([r["ndcg10"] for r in results])
        n20 = np.array([r["ndcg20"] for r in results])
        mrr = np.array([r["mrr"] for r in results])

        d10 = 100 * (h10.mean() - base_h10)
        d20 = 100 * (h20.mean() - base_h20)
        print(f"{w:>8.1f}{h10.mean():>11.1%}±{n10.std():>4.1%}{h20.mean():>11.1%}"
              f"{n10.mean():>12.3f}{n20.mean():>12.3f}{mrr.mean():>10.3f}{d10:>13.1f}pp{d20:>13.1f}pp")

    best_w = max(WEIGHTS, key=lambda w: np.mean([r["hit20"] for r in results_by_weight[w]]))
    print(f"\nBest weight by Hit@20: {best_w}")
