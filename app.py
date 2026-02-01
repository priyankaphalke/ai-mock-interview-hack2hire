import streamlit as st

# ================= PAGE CONFIG =================
st.set_page_config(page_title="AI Mock Interview", layout="centered")

# ================= GLOBAL STYLES =================
st.markdown(
    """
    <style>
    body {
        background-color: #f7f9fc;
    }
    .main {
        background-color: #ffffff;
        padding: 2rem;
        border-radius: 10px;
    }
    h1, h2, h3 {
        color: #1f2937;
    }
    .stButton>button {
        background-color: #2563eb;
        color: white;
        border-radius: 8px;
        padding: 0.6rem 1.4rem;
        border: none;
        font-size: 16px;
    }
    .stButton>button:hover {
        background-color: #1d4ed8;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ================= SESSION STATE =================
if "stage" not in st.session_state:
    st.session_state.stage = 0
if "scores" not in st.session_state:
    st.session_state.scores = []

# ================= HOME =================
if st.session_state.stage == 0:
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("<h1 style='text-align:center;'>🎯 AI-Powered Mock Interview Platform</h1>", unsafe_allow_html=True)
    st.markdown(
        "<p style='text-align:center; font-size:18px;'>"
        "Simulate real interviews with adaptive questions and readiness scoring."
        "</p>",
        unsafe_allow_html=True
    )

    st.markdown("<br><br>", unsafe_allow_html=True)

    col = st.columns([1,2,1])
    with col[1]:
        if st.button("▶️ Start Mock Interview"):
            st.session_state.stage = 1

# ================= STAGE 1 =================
elif st.session_state.stage == 1:
    st.title("📄 Resume & Job Description")

    col1, col2 = st.columns(2)
    with col1:
        resume = st.text_area("Resume", height=250)
    with col2:
        jd = st.text_area("Job Description", height=250)

    if st.button("🚀 Start Interview"):
        if resume and jd:
            st.session_state.stage = 2
        else:
            st.warning("Please fill both fields")

# ================= STAGE 2 =================
elif st.session_state.stage == 2:
    st.title("🎤 Interview Question")

    question = "What is a REST API and why is it used?"
    st.info(question)

    answer = st.text_area("Your Answer", height=150)

    if st.button("📤 Submit Answer"):
        if answer:
            st.session_state.scores.append(78)
            st.session_state.stage = 3
        else:
            st.warning("Please write an answer")

# ================= STAGE 3 =================
elif st.session_state.stage == 3:
    st.title("📊 Response Evaluation")

    score = st.session_state.scores[-1]
    st.metric("Score", f"{score}/100")
    st.success("Good explanation, but could include more real-world examples.")

    if st.button("🏁 Finish Interview"):
        st.session_state.stage = 4

# ================= STAGE 4 =================
elif st.session_state.stage == 4:
    st.title("🏁 Final Interview Report")

    final_score = sum(st.session_state.scores) // len(st.session_state.scores)

    st.progress(final_score / 100)

    st.json({
        "final_score": final_score,
        "readiness_level": "Strong",
        "strengths": ["Technical fundamentals", "Clear communication"],
        "weaknesses": ["Time management"],
        "actionable_feedback": "Practice timed mock interviews.",
        "hiring_recommendation": "Proceed"
    })

    if st.button("🏠 Back to Home"):
        st.session_state.stage = 0
        st.session_state.scores = []
