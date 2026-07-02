import numpy as np
import faiss

# -----------------------------
# LOAD EMBEDDINGS
# -----------------------------
def load_data():
    embeddings = np.load("embeddings/candidate_embeddings.npy")
    ids = np.load("embeddings/candidate_ids.npy", allow_pickle=True)
    return embeddings, ids


# -----------------------------
# BUILD FAISS INDEX
# -----------------------------
def build_index(embeddings):
    dim = embeddings.shape[1]

    index = faiss.IndexFlatL2(dim)  # simple + fast for CPU
    index.add(embeddings.astype(np.float32))

    return index


# -----------------------------
# SEARCH FUNCTION
# -----------------------------
def search(index, query_vector, k=10):
    query_vector = np.array([query_vector]).astype(np.float32)
    distances, indices = index.search(query_vector, k)
    return distances[0], indices[0]


# -----------------------------
# MAIN
# -----------------------------
if __name__ == "__main__":
    embeddings, ids = load_data()

    print("Loading FAISS index...")
    index = build_index(embeddings)

    print("Index built:", index.ntotal, "vectors")

    # quick test (fake query)
    test_query = np.random.rand(384).astype(np.float32)

    distances, results = search(index, test_query)

    print("\nTop matches:")
    for i, idx in enumerate(results):
        print(i+1, ids[idx], distances[i])