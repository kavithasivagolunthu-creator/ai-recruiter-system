def calculate_score(candidate, job):
   from embeddings.embedder import semantic_score

def calculate_score(candidate, job):

    score = 0

    # ---------------- Skills Match ----------------
    candidate_skills = set(candidate["skills"].lower().replace(" ", "").split(","))
    job_skills = set(job["skills"].lower().replace(" ", "").split(","))

    match_count = len(candidate_skills.intersection(job_skills))
    total_required = len(job_skills)

    if total_required > 0:
        score += (match_count / total_required) * 40

    # ---------------- Experience Match ----------------
    try:
        if float(candidate["experience"]) >= float(job["experience"]):
            score += 20
        else:
            score += 10
    except:
        score += 5

    # ---------------- Education Bonus ----------------
    if "mtech" in candidate["education"].lower():
        score += 10
    else:
        score += 5

    # ---------------- AI SEMANTIC SCORE ----------------
    try:
        score += semantic_score(candidate, job) * 2
    except:
        pass

    return round(score, 2)
    def explain_score(candidate, job):
    reasons = []

    candidate_skills = set(candidate["skills"].lower().split(","))
    job_skills = set(job["skills"].lower().split(","))

    common = candidate_skills.intersection(job_skills)
    if common:
        reasons.append(f"Matched skills: {', '.join(common)}")

    if int(candidate["experience"]) >= int(job["experience"]):
        reasons.append("Meets experience requirement")

    if "mtech" in candidate["education"].lower():
        reasons.append("Strong education background")

    return " | ".join(reasons)