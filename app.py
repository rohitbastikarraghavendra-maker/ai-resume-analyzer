import streamlit as st
from utils import extract_text_from_pdf, calculate_similarity, get_missing_keywords

# Page config
st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

# Header
st.markdown(
    "<h1 style='text-align: center;'>📄 AI Resume Analyzer</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align: center;'>Check how well your resume matches a job description</p>",
    unsafe_allow_html=True
)

st.markdown("---")

# Input Section
col1, col2 = st.columns(2)

with col1:
    st.subheader("📤 Upload Resume")
    uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

with col2:
    st.subheader("📝 Job Description")
    job_description = st.text_area("Paste Job Description", height=200)

st.markdown("---")

# ✅ Button Trigger
analyze = st.button("🚀 Analyze Resume")

# Main Logic
if analyze:

    if not uploaded_file:
        st.warning("Please upload a resume.")
    elif not job_description:
        st.warning("Please paste a job description.")
    else:
        resume_text = extract_text_from_pdf(uploaded_file)

        similarity = calculate_similarity(resume_text, job_description)
        score = similarity * 100

        missing_keywords = get_missing_keywords(resume_text, job_description)

        # 📊 Score Section
        st.subheader("📊 Match Score")

        col1, col2 = st.columns([1, 3])

        with col1:
            st.metric("Score", f"{score:.2f}%")

        with col2:
            st.progress(int(score))

        # ⭐ Rating
        if score > 75:
            st.success("🔥 Excellent Match")
        elif score > 50:
            st.info("👍 Good Match")
        else:
            st.warning("⚠️ Needs Improvement")

        st.markdown("---")

        # Skills + Suggestions
        col1, col2 = st.columns(2)

        # 🚫 Missing Skills
        with col1:
            st.subheader("🚫 Missing Skills")

            if missing_keywords:
                for skill in missing_keywords:
                    st.markdown(f"🔹 {skill}")
            else:
                st.success("All important skills are present!")

        # 💡 Suggestions
        with col2:
            st.subheader("💡 Suggestions")

            if score < 50:
                st.markdown("🔸 Add relevant technical skills")
                st.markdown("🔸 Include projects based on job role")
                st.markdown("🔸 Customize resume for this job")

            elif score < 75:
                st.markdown("🔸 Improve project descriptions")
                st.markdown("🔸 Add measurable achievements")
                st.markdown("🔸 Highlight tools and technologies")

            else:
                st.markdown("🔸 Optimize formatting")
                st.markdown("🔸 Keep resume concise")
                st.markdown("🔸 Fine-tune keywords")