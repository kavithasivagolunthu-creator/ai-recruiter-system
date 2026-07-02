import time
import streamlit as st

from utils.candidate_text_builder import build_candidate_text
from utils.candidate_processor import extract_candidate_features
from parsers.job_parser import load_job_description, extract_keywords
from utils.candidate_loader import load_candidates

# -------------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------------

st.set_page_config(
    page_title="TalentMatch AI",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------------------------------
# SIDEBAR
# -------------------------------------------------------

st.sidebar.title("🎯 TalentMatch AI")

st.sidebar.success("System Status : Online")

st.sidebar.markdown("---")

st.sidebar.markdown("""
### Modules

✅ Candidate Loader

✅ Candidate Processing

✅ Job Parser

✅ Keyword Extraction

✅ Ranking Engine

✅ CSV Export
""")

st.sidebar.markdown("---")

st.sidebar.info(
"""
Hackathon Project

AI Powered Candidate Ranking System

Built using

• Python

• Streamlit

• FAISS

• NLP
"""
)

# -------------------------------------------------------
# HEADER
# -------------------------------------------------------

st.title("🎯 TalentMatch AI")

st.caption("AI Powered Resume Screening and Candidate Ranking Platform")

st.markdown("---")

# -------------------------------------------------------
# LOADING ANIMATION
# -------------------------------------------------------

progress = st.progress(0)

for i in range(100):
    time.sleep(0.005)
    progress.progress(i + 1)

progress.empty()

# -------------------------------------------------------
# LOAD DATA
# -------------------------------------------------------

candidates = load_candidates("data/raw/candidates.jsonl")

# -------------------------------------------------------
# DASHBOARD METRICS
# -------------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Candidates",
    f"{len(candidates):,}"
)

col2.metric(
    "Job Description",
    "Loaded"
)

col3.metric(
    "Ranking Engine",
    "FAISS"
)

col4.metric(
    "Status",
    "Ready"
)

st.markdown("---")

# -------------------------------------------------------
# SYSTEM STATUS
# -------------------------------------------------------

with st.expander("🚀 Pipeline Status", expanded=True):

    st.success("Candidates Loaded")

    st.success("Job Description Parsed")

    st.success("Keywords Extracted")

    st.success("System Ready")

st.markdown("---")

# -------------------------------------------------------
# FIRST CANDIDATE
# -------------------------------------------------------

left, right = st.columns([1,1])

with left:

    st.subheader("👤 Raw Candidate")

    st.json(candidates[0])

with right:

    st.subheader("🧠 Processed Candidate")

    processed = extract_candidate_features(candidates[0])

    st.json(processed)

st.markdown("---")

# -------------------------------------------------------
# CANDIDATE TEXT
# -------------------------------------------------------

candidate_text = build_candidate_text(candidates[0])

st.subheader("📄 Candidate Text Representation")

st.text_area(
    "",
    candidate_text,
    height=250
)

st.markdown("---")

# -------------------------------------------------------
# JOB DESCRIPTION
# -------------------------------------------------------

job_text = load_job_description("data/raw/job_description.txt")

st.subheader("📄 Job Description")

st.text_area(
    "",
    job_text,
    height=220
)

st.markdown("---")

# -------------------------------------------------------
# KEYWORDS
# -------------------------------------------------------

keywords = extract_keywords(job_text)

st.subheader("🎯 Extracted Skills")

cols = st.columns(4)

for i, skill in enumerate(keywords):
    cols[i % 4].success(skill)

st.markdown("---")

# -------------------------------------------------------
# PIPELINE
# -------------------------------------------------------

st.subheader("⚙ AI Recruitment Pipeline")

st.info("""
📄 Job Description

⬇

🧠 NLP Processing

⬇

🎯 Keyword Extraction

⬇

📑 Resume Processing

⬇

⚡ FAISS Similarity Search

⬇

🏆 Candidate Ranking

⬇

📄 CSV Export
""")

st.markdown("---")

# -------------------------------------------------------
# FOOTER
# -------------------------------------------------------

st.caption(
"Built for Redrob AI Hackathon • TalentMatch AI • FAISS + NLP + Python + Streamlit"
)