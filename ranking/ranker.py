import sys
import os

sys.path.append(os.path.abspath("."))

from embeddings.embedder import get_text_embedding
from ranking.faiss_index import load_data, build_index, search

# -----------------------------
# LOAD CANDIDATES + INDEX
# -----------------------------
embeddings, candidate_ids = load_data()
index = build_index(embeddings)


# -----------------------------
# RANKING FUNCTION
# -----------------------------
def rank_candidates(job_description, top_k=100):
    job_vec = get_text_embedding(job_description)

    distances, indices = search(index, job_vec, k=top_k)

    results = []

    for rank, idx in enumerate(indices):
        similarity = round(1 / (1 + float(distances[rank])), 4)

        reason = (
            "Matched technical profile based on candidate skills "
            "and overall similarity."
        )

        results.append({
            "candidate_id": candidate_ids[idx],
            "rank": rank + 1,
            "score": similarity,
            "reasoning": reason
        })

    return results


# -----------------------------
# TEST RUN
# -----------------------------
if __name__ == "__main__":
    job = "python developer machine learning experience flask fastapi"

    results = rank_candidates(job)

    print("\nTop Candidates:\n")

    for r in results:
        print(r)