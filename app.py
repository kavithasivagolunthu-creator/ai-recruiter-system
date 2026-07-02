import streamlit as st
from utils.candidate_processor import extract_candidate_features
from parsers.job_parser import load_job_description, extract_keywords
from utils.candidate_loader import load_candidates

st.set_page_config(page_title="AI Recruiter System", layout="wide")

st.title("🤖 AI Recruiter System")

candidates = load_candidates("data/raw/candidates.jsonl")

st.success(f"Loaded {len(candidates)} candidates!")

st.write("First Candidate:")

st.json(candidates[0])
st.divider()

st.subheader("🧠 Processed Candidate")

processed_candidate = extract_candidate_features(candidates[0])

st.json(processed_candidate)
st.divider()

st.subheader("📄 Job Description")

job_text = load_job_description("data/raw/job_description.txt")

st.text(job_text[:600])

st.subheader("🎯 Extracted Keywords")

keywords = extract_keywords(job_text)

st.write(keywords)

