def extract_candidate_features(candidate):
    """
    Extract the important fields from one candidate profile.
    """

    profile = candidate.get("profile", {})
    signals = candidate.get("redrob_signals", {})

    skills = [
        skill.get("name", "")
        for skill in candidate.get("skills", [])
    ]

    career_titles = [
        job.get("title", "")
        for job in candidate.get("career_history", [])
    ]

    career_companies = [
        job.get("company", "")
        for job in candidate.get("career_history", [])
    ]

    education = [
        edu.get("degree", "")
        for edu in candidate.get("education", [])
    ]

    return {
        "candidate_id": candidate.get("candidate_id", ""),
        "title": profile.get("current_title", ""),
        "company": profile.get("current_company", ""),
        "experience": profile.get("years_of_experience", 0),
        "skills": skills,
        "career_titles": career_titles,
        "career_companies": career_companies,
        "education": education,

        # Behavioral Signals
        "open_to_work": signals.get("open_to_work_flag", False),
        "response_rate": signals.get("recruiter_response_rate", 0),
        "github_score": signals.get("github_activity_score", -1),
        "notice_period": signals.get("notice_period_days", 180),
        "relocation": signals.get("willing_to_relocate", False)
    }