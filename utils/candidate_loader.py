import json

def load_candidates(file_path):
    """
    Load candidates from a JSONL file.
    Returns a list of candidate dictionaries.
    Skips invalid JSON lines safely.
    """
    candidates = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            if not line:
                continue

            try:
                candidate = json.loads(line)
                candidates.append(candidate)
            except json.JSONDecodeError:
                print(f"Skipping invalid JSON at line {line_number}")

    return candidates