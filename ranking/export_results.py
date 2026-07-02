import csv
import sys
import os

sys.path.append(os.path.abspath("."))

from ranking.ranker import rank_candidates


def export_results(job_description, output_file="output.csv"):
    results = rank_candidates(job_description, top_k=100)

    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "candidate_id",
                "rank",
                "score",
                "reasoning"
            ]
        )

        writer.writeheader()
        writer.writerows(results)

    print("✅ output.csv generated successfully")


if __name__ == "__main__":
    job = "python developer machine learning flask fastapi"

    export_results(job)