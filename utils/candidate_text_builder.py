"""
utils/candidate_text_builder.py

Builds a single, dense natural-language text representation of a candidate
profile, optimized as input to a sentence-transformer embedding model.

Design principles
------------------
1. Recency-weighted career history: most recent / current roles appear
   first, since they are the strongest signal of what a candidate can do
   *today*. Sentence-transformer models do not attend equally to every
   token in a long input, so ordering by relevance matters.
2. Signal density over keyword stuffing: skills are annotated with
   proficiency, endorsements, and duration, so a downstream trust/behavioral
   multiplier (or the embedding itself) can distinguish a claimed skill from
   a demonstrated one. A candidate who lists "Python" with 0 endorsements
   and 1 month of duration reads differently than one with 40 endorsements
   and 60 months.
3. Defensive parsing: every field access is optional-safe. Candidate JSON
   in a 100K-row dataset will have missing/null/malformed fields somewhere;
   this module must never raise on a single bad candidate and must never
   silently produce an empty string that would embed as noise.
4. No scoring, no ranking, no embedding calls. This module's only
   responsibility is producing the text string.
"""

from __future__ import annotations

import logging
from datetime import date, datetime
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


def build_candidate_text(candidate: Dict[str, Any]) -> str:
    """
    Build a single natural-language text blob representing a candidate,
    suitable for embedding with a sentence-transformer model.

    Parameters
    ----------
    candidate : Dict[str, Any]
        One raw candidate JSON object conforming to
        data/raw/candidate_schema.json. Expected top-level keys:
        candidate_id, profile, career_history, education, skills,
        certifications (optional), languages (optional), redrob_signals.

    Returns
    -------
    str
        A multi-section plain-text representation of the candidate,
        composed of: profile summary, current role, career history
        (most recent first), education, skills, certifications, and
        languages. Sections with no data are omitted entirely rather
        than emitted empty, so the embedding model never sees boilerplate
        with no content.

    Notes
    -----
    - This function never raises on malformed input. Missing or malformed
      sub-sections are logged at WARNING level and skipped.
    - candidate_id is intentionally excluded from the returned text: it is
      an opaque identifier with no semantic value and would only add noise
      to the embedding space.

    Example
    -------
    >>> text = build_candidate_text(candidate_dict)
    >>> len(text) > 0
    True
    """
    if not isinstance(candidate, dict):
        logger.warning(
            "build_candidate_text received a non-dict candidate (type=%s); "
            "returning empty string.",
            type(candidate).__name__,
        )
        return ""

    sections: List[str] = []

    profile_section = _build_profile_section(candidate.get("profile"))
    if profile_section:
        sections.append(profile_section)

    career_section = _build_career_history_section(candidate.get("career_history"))
    if career_section:
        sections.append(career_section)

    education_section = _build_education_section(candidate.get("education"))
    if education_section:
        sections.append(education_section)

    skills_section = _build_skills_section(candidate.get("skills"))
    if skills_section:
        sections.append(skills_section)

    certifications_section = _build_certifications_section(
        candidate.get("certifications")
    )
    if certifications_section:
        sections.append(certifications_section)

    languages_section = _build_languages_section(candidate.get("languages"))
    if languages_section:
        sections.append(languages_section)

    return "\n\n".join(sections).strip()


# ---------------------------------------------------------------------------
# Section builders
# ---------------------------------------------------------------------------


def _build_profile_section(profile: Optional[Dict[str, Any]]) -> str:
    """Build the headline/summary/current-role section."""
    if not isinstance(profile, dict) or not profile:
        logger.warning("Candidate is missing a valid 'profile' object.")
        return ""

    lines: List[str] = []

    headline = _clean_str(profile.get("headline"))
    summary = _clean_str(profile.get("summary"))
    if headline:
        lines.append(headline)
    if summary:
        lines.append(summary)

    current_title = _clean_str(profile.get("current_title"))
    current_company = _clean_str(profile.get("current_company"))
    current_industry = _clean_str(profile.get("current_industry"))
    current_company_size = _clean_str(profile.get("current_company_size"))
    years_exp = profile.get("years_of_experience")
    location = _clean_str(profile.get("location"))
    country = _clean_str(profile.get("country"))

    current_role_bits: List[str] = []
    if current_title and current_company:
        current_role_bits.append(f"Currently {current_title} at {current_company}")
    elif current_title:
        current_role_bits.append(f"Currently working as {current_title}")

    if current_industry:
        current_role_bits.append(f"in the {current_industry} industry")
    if current_company_size:
        current_role_bits.append(f"({current_company_size} employees)")

    if current_role_bits:
        lines.append(" ".join(current_role_bits) + ".")

    meta_bits: List[str] = []
    if isinstance(years_exp, (int, float)):
        meta_bits.append(f"{years_exp} years of total professional experience.")
    location_bits = ", ".join(b for b in [location, country] if b)
    if location_bits:
        meta_bits.append(f"Based in {location_bits}.")
    if meta_bits:
        lines.append(" ".join(meta_bits))

    if not lines:
        logger.warning("Profile object present but yielded no usable text fields.")
        return ""

    return "Profile:\n" + " ".join(lines)


def _build_career_history_section(
    career_history: Optional[List[Dict[str, Any]]]
) -> str:
    """Build the career history section, ordered current-role-first then
    by most recent start_date descending."""
    if not isinstance(career_history, list) or not career_history:
        logger.warning("Candidate has no usable 'career_history' entries.")
        return ""

    def sort_key(entry: Dict[str, Any]) -> tuple:
        is_current = bool(entry.get("is_current"))
        start = _parse_date(entry.get("start_date"))
        # current roles first, then descending by start date
        return (0 if is_current else 1, -(start.toordinal() if start else 0))

    valid_entries = [e for e in career_history if isinstance(e, dict)]
    if not valid_entries:
        logger.warning("'career_history' entries were present but none were dicts.")
        return ""

    ordered = sorted(valid_entries, key=sort_key)

    lines: List[str] = ["Career History (most recent first):"]
    for entry in ordered:
        title = _clean_str(entry.get("title"))
        company = _clean_str(entry.get("company"))
        industry = _clean_str(entry.get("industry"))
        company_size = _clean_str(entry.get("company_size"))
        duration_months = entry.get("duration_months")
        is_current = bool(entry.get("is_current"))
        description = _clean_str(entry.get("description"))

        if not title and not company:
            continue

        header_bits: List[str] = []
        if title and company:
            header_bits.append(f"- {title} at {company}")
        elif title:
            header_bits.append(f"- {title}")
        else:
            header_bits.append(f"- Role at {company}")

        qualifiers: List[str] = []
        if industry:
            qualifiers.append(industry)
        if company_size:
            qualifiers.append(f"{company_size} employees")
        if qualifiers:
            header_bits.append(f"({', '.join(qualifiers)})")

        if isinstance(duration_months, (int, float)):
            duration_label = "current role, " if is_current else ""
            header_bits.append(f"[{duration_label}{int(duration_months)} months]")
        elif is_current:
            header_bits.append("[current role]")

        lines.append(" ".join(header_bits) + (":" if description else "."))
        if description:
            lines.append(f"  {description}")

    if len(lines) == 1:
        # only the header line was added, no real entries
        logger.warning("Career history yielded no valid entries after filtering.")
        return ""

    return "\n".join(lines)


def _build_education_section(education: Optional[List[Dict[str, Any]]]) -> str:
    """Build the education section. Empty education is valid (schema allows
    minItems: 0) and is silently omitted."""
    if not isinstance(education, list) or not education:
        return ""

    lines: List[str] = ["Education:"]
    for entry in education:
        if not isinstance(entry, dict):
            continue

        degree = _clean_str(entry.get("degree"))
        field = _clean_str(entry.get("field_of_study"))
        institution = _clean_str(entry.get("institution"))
        start_year = entry.get("start_year")
        end_year = entry.get("end_year")
        grade = _clean_str(entry.get("grade"))

        if not degree and not institution:
            continue

        bits: List[str] = ["-"]
        if degree and field:
            bits.append(f"{degree} in {field}")
        elif degree:
            bits.append(degree)
        elif field:
            bits.append(field)

        if institution:
            bits.append(f"from {institution}")

        if start_year and end_year:
            bits.append(f"({start_year}-{end_year})")
        elif end_year:
            bits.append(f"(graduated {end_year})")

        if grade:
            bits.append(f"- {grade}")

        lines.append(" ".join(bits))

    if len(lines) == 1:
        return ""

    return "\n".join(lines)


def _build_skills_section(skills: Optional[List[Dict[str, Any]]]) -> str:
    """Build the skills section. Each skill is annotated with proficiency,
    endorsements, and duration so downstream scoring can distinguish a
    claimed skill from a demonstrated one."""
    if not isinstance(skills, list) or not skills:
        logger.warning("Candidate has no usable 'skills' entries.")
        return ""

    entries: List[str] = []
    for skill in skills:
        if not isinstance(skill, dict):
            continue

        name = _clean_str(skill.get("name"))
        if not name:
            continue

        proficiency = _clean_str(skill.get("proficiency"))
        endorsements = skill.get("endorsements")
        duration_months = skill.get("duration_months")

        descriptors: List[str] = []
        if proficiency:
            descriptors.append(proficiency)
        if isinstance(endorsements, (int, float)) and endorsements > 0:
            descriptors.append(f"{int(endorsements)} endorsements")
        if isinstance(duration_months, (int, float)) and duration_months > 0:
            descriptors.append(f"{int(duration_months)} months used")

        if descriptors:
            entries.append(f"{name} ({', '.join(descriptors)})")
        else:
            entries.append(name)

    if not entries:
        return ""

    return "Skills:\n" + ", ".join(entries) + "."


def _build_certifications_section(
    certifications: Optional[List[Dict[str, Any]]]
) -> str:
    """Build the certifications section. Optional field; silently omitted
    if absent or empty."""
    if not isinstance(certifications, list) or not certifications:
        return ""

    entries: List[str] = []
    for cert in certifications:
        if not isinstance(cert, dict):
            continue
        name = _clean_str(cert.get("name"))
        issuer = _clean_str(cert.get("issuer"))
        year = cert.get("year")

        if not name:
            continue

        bits = [name]
        if issuer:
            bits.append(f"({issuer}")
            bits[-1] += f", {year})" if year else ")"
        elif year:
            bits.append(f"({year})")

        entries.append(" ".join(bits))

    if not entries:
        return ""

    return "Certifications:\n" + ", ".join(entries) + "."


def _build_languages_section(languages: Optional[List[Dict[str, Any]]]) -> str:
    """Build the languages section. Optional field; silently omitted if
    absent or empty."""
    if not isinstance(languages, list) or not languages:
        return ""

    entries: List[str] = []
    for lang in languages:
        if not isinstance(lang, dict):
            continue
        name = _clean_str(lang.get("language"))
        proficiency = _clean_str(lang.get("proficiency"))
        if not name:
            continue
        entries.append(f"{name} ({proficiency})" if proficiency else name)

    if not entries:
        return ""

    return "Languages:\n" + ", ".join(entries) + "."


# ---------------------------------------------------------------------------
# Small utilities
# ---------------------------------------------------------------------------


def _clean_str(value: Any) -> str:
    """Coerce a value to a stripped string, treating None/non-str as empty.
    Guards against schema drift (e.g. a number where a string is expected)
    without raising."""
    if value is None:
        return ""
    if not isinstance(value, str):
        return str(value).strip()
    return value.strip()


def _parse_date(value: Any) -> Optional[date]:
    """Parse an ISO-format date string (YYYY-MM-DD) safely. Returns None
    on missing/null/malformed input rather than raising, since career_history
    end_date is nullable per schema and start_date can be malformed in a
    100K-row synthetic dataset."""
    if not value or not isinstance(value, str):
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        logger.warning("Could not parse date value: %r", value)
        return None
