import streamlit as st
from groq import Groq

# Page config
st.set_page_config(
    page_title="AI Interview Coach",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main { background-color: #f5f7fa; }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 8px;
        padding: 10px 24px;
        font-size: 16px;
    }
    .stTextArea>div>textarea {
    border-radius: 8px;
    color: #000000 !important;
    background-color: #ffffff !important;
}
.stTextInput>div>div>input {
    color: #000000 !important;
    background-color: #ffffff !important;
}
p, li, label {
    color: #000000 !important;
}
    </style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("⚙️ Settings")
    api_key = st.text_input("Enter Groq API Key", type="password")
    st.markdown("---")
    st.markdown("### 💡 Interview Tips")
    st.markdown("""
    - Be specific with examples
    - Use STAR method for behavioral questions
    - Keep answers under 2 minutes
    - Show enthusiasm for the role
    """)
    st.markdown("---")
    st.markdown("Built by **Radhika** 🚀")

# Main content
st.title("🤖 AI Interview Coach")
st.caption("Practice interviews and get instant AI feedback")

# Input section
col1, col2 = st.columns(2)
with col1:
    job_role = st.text_input("💼 Job Role", placeholder="e.g. ML Engineer, Full Stack Developer")
with col2:
    experience = st.selectbox("📊 Experience Level",
                               ["Fresher", "1-2 years", "3-5 years", "5+ years"])

skills = st.text_input("🛠️ Your Skills", placeholder="e.g. Python, React, Machine Learning")

# Generate questions
if st.button("🚀 Generate Interview Questions"):
    if not api_key:
        st.error("Please enter your Groq API key in the sidebar!")
    elif not job_role:
        st.error("Please enter a job role!")
    else:
        with st.spinner("Generating questions..."):
            try:
                client = Groq(api_key=api_key)

                prompt = f"""Generate exactly 5 interview questions for:
- Job Role: {job_role}
- Experience Level: {experience}
- Skills: {skills}

Mix technical and behavioral questions.
Format as:
1. [question]
2. [question]
3. [question]
4. [question]
5. [question]"""

                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[{"role": "user", "content": prompt}]
                )

                st.session_state.questions = response.choices[0].message.content
                st.session_state.job_role = job_role
                st.session_state.api_key = api_key
                st.success("Questions generated!")

            except Exception as e:
                st.error(f"Error: {str(e)}")

# Show questions and answer section
if "questions" in st.session_state:
    st.markdown("---")
    st.subheader("📋 Your Interview Questions")
    st.markdown(st.session_state.questions)

    st.markdown("---")
    st.subheader("✍️ Your Answers")
    st.caption("Answer all 5 questions below")

    answers = st.text_area("Type your answers here (label each as 1. 2. 3. etc)",
                            height=250,
                            placeholder="1. My answer to question 1...\n2. My answer to question 2...")

    if st.button("📊 Get Feedback & Score"):
        if not answers:
            st.error("Please write your answers first!")
        else:
            with st.spinner("Analyzing your answers..."):
                try:
                    client = Groq(api_key=st.session_state.api_key)

                    feedback_prompt = f"""You are an expert interview coach.

Job Role: {st.session_state.job_role}

Questions asked:
{st.session_state.questions}

Candidate answers:
{answers}

Give detailed feedback in this format for each answer:
**Question [N]:**
- Score: [X/10]
- What was good: [feedback]
- What to improve: [feedback]

At the end give:
**Overall Score: [X/10]**
**Summary:** [2-3 lines of overall feedback]
**Top tip:** [one actionable tip]"""

                    response = client.chat.completions.create(
                        model="llama-3.3-70b-versatile",
                        messages=[{"role": "user", "content": feedback_prompt}]
                    )

                    feedback = response.choices[0].message.content

                    st.markdown("---")
                    st.subheader("📊 Your Feedback & Scores")
                    st.markdown(feedback)
                    st.balloons()
                    st.success("Great job completing the interview! Keep practicing 🚀")

                except Exception as e:
                    st.error(f"Error: {str(e)}")

# Reset button
if "questions" in st.session_state:
    st.markdown("---")
    if st.button("🔄 Start New Interview"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.experimental_rerun()