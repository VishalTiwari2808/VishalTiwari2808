"""CareerLens AI — local-first resume and job description matcher."""
import streamlit as st
from careerlens.matcher import semantic_similarity, build_match_result
from careerlens.parser import extract_pdf_text
from careerlens.skills import extract_skills

st.set_page_config(page_title="CareerLens AI", page_icon="🧭", layout="wide")
st.title("🧭 CareerLens AI")
st.subheader("Understand how your resume aligns with a job description")
st.write("Semantic NLP matching with an explainable skill comparison. Resume text is processed by this app and is not saved by the application.")

with st.sidebar:
    st.header("About this tool")
    st.markdown("""
    **Embedding model:** `all-MiniLM-L6-v2`

    **Approach:** Sentence embeddings + cosine similarity + transparent skill extraction.

    **Privacy:** No account, database, or third-party inference API is used by this app. The pretrained model may be downloaded on first use.
    """)

st.markdown("### 1. Add your resume")
input_method = st.radio("Resume input", ["Paste text", "Upload PDF"], horizontal=True)
resume_text = ""

if input_method == "Paste text":
    resume_text = st.text_area("Resume text", height=240, placeholder="Paste the text from your resume here...")
else:
    uploaded_file = st.file_uploader("Upload a text-based PDF resume", type=["pdf"])
    if uploaded_file is not None:
        try:
            resume_text = extract_pdf_text(uploaded_file.getvalue())
            st.success("PDF text extracted. The file is held in memory for this session.")
            with st.expander("Preview extracted text"):
                st.text(resume_text[:5000])
        except ValueError as error:
            st.error(str(error))

st.markdown("### 2. Add the job description")
job_text = st.text_area("Job description", height=240, placeholder="Paste the full job description here...")
analyze = st.button("Analyze match", type="primary", use_container_width=True)

if analyze:
    if len(resume_text.strip()) < 40:
        st.error("Please provide more resume text (at least 40 characters).")
    elif len(job_text.strip()) < 40:
        st.error("Please provide a fuller job description (at least 40 characters).")
    else:
        with st.spinner("Loading the language model and comparing documents..."):
            try:
                score = semantic_similarity(resume_text, job_text)
                result = build_match_result(score, extract_skills(resume_text), extract_skills(job_text))
            except Exception:
                st.error("The model could not complete the analysis. Check your internet connection for the first model download, then try again.")
            else:
                st.markdown("## Analysis")
                left, middle, right = st.columns(3)
                left.metric("Semantic similarity", f"{max(0.0, min(1.0, result.similarity)) * 100:.1f}%")
                middle.metric("Matching listed skills", len(result.matching_skills))
                right.metric("Potential skill gaps", len(result.missing_skills))
                st.progress(max(0.0, min(1.0, result.similarity)))
                st.caption("The percentage is cosine similarity clipped to a 0–100 display range, not a probability, candidate ranking, or hiring recommendation.")

                st.markdown("### Skills detected in both documents")
                st.write(" · ".join(result.matching_skills) if result.matching_skills else "No shared terms from the current skill vocabulary were detected.")
                col_a, col_b = st.columns(2)
                with col_a:
                    st.markdown("#### Skills detected in your resume")
                    st.write(" · ".join(result.resume_skills) if result.resume_skills else "None detected")
                with col_b:
                    st.markdown("#### Job skills not detected in your resume")
                    st.write(" · ".join(result.missing_skills) if result.missing_skills else "None detected")
                st.warning("Review the original documents. Keyword detection can miss synonyms, context, transferable skills, and skills described in different words. A missing keyword does not mean you lack that ability.")

st.divider()
st.caption("CareerLens AI is an educational decision-support prototype. It does not make employment decisions and should not be used to automatically screen candidates.")
