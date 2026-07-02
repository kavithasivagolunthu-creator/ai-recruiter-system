def load_job_description(path):
    """Load the job description from a Markdown file."""
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


def extract_keywords(job_text):
    """Extract important keywords from the job description."""

    keywords = [
        "python",
        "embeddings",
        "retrieval",
        "ranking",
        "llm",
        "faiss",
        "pinecone",
        "weaviate",
        "qdrant",
        "elasticsearch",
        "opensearch",
        "evaluation",
        "ndcg",
        "mrr",
        "map",
        "hybrid search",
        "recommendation",
        "machine learning",
    ]

    job_lower = job_text.lower()

    found = []

    for keyword in keywords:
        if keyword in job_lower:
            found.append(keyword)

    return found