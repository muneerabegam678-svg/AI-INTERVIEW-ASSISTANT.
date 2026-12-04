
import streamlit as st
from google import genai
from google.genai import types

# =====================================
# 1. PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="AI INTERVIEW ASSISTANT",
    page_icon="💛",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================
# 2. CUSTOM CSS
# =====================================

st.markdown("""
<style>
.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    margin-top: 35px;
}
.creator {
    text-align: center;
    color: #999999;
    margin-bottom: 30px;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# 3. SIDEBAR - PROFILE
# =====================================

st.sidebar.title("AI INTERVIEW ASSISTANT")

with st.sidebar.expander("👤 Your Profile"):

    name = st.text_input("Name")

    year = st.selectbox(
        "Year",
        ["1st Year", "2nd Year", "3rd Year", "4th Year"]
    )

    college = st.text_input("College")

    introduction = st.text_area("Self Introduction")

# =====================================
# 4. PROJECT DESCRIPTION
# =====================================

with st.sidebar.expander("📋 Project_Description"):

    project_title = st.text_input("Project Title")

    project_description = st.text_area(
        "Project Description"
    )

# =====================================
# 5. MODEL SELECTION
# =====================================

st.sidebar.divider()
st.sidebar.subheader("AI_MODEL 🤖")

model_choice = st.sidebar.radio(
    "Select Gemini Model",
    [
        "Gemini 3.8 Flash",
        "Gemini 3.5 Flash Lite",
        "Gemini 4 Hydrogen"
    ]
)

model_ids = {
    "Gemini 3.8 Flash": "gemini-3.8-flash",
    "Gemini 3.5 Flash Lite": "gemini-3.5-flash-lite",
    "Gemini 4 Hydrogen": "gemini-4-hydrogen"
}

# =====================================
# 6. MAIN PAGE
# =====================================

st.markdown(
    '<div class="main-title">'
    'AI INTERVIEW ASSISTANT 💛</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="creator">'
    'Created by MUNEERA BEGAM</div>',
    unsafe_allow_html=True
)

# =====================================
# 7. JOB ROLE
# =====================================

role = st.selectbox(
    "JOB_ROLE 😎",
    [
        "Python developer",
        "Java developer",
        "Data analyst",
        "AI Engineer",
        "Machine Learning Engineer",
        "Full Stack Developer",
        "Data Scientist",
        "Software Engineer"
    ]
)

# =====================================
# 8. DIFFICULTY
# =====================================

difficulty = st.selectbox(
    "Level 🧑‍💻",
    ["Beginner", "Intermediate", "Advanced"]
)

# =====================================
# 9. GEMINI API FUNCTION
# =====================================

def generate_response(prompt, selected_model):

    api_key = st.secrets.get("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "Gemini API key missing. "
            "Add GEMINI_API_KEY in Streamlit Secrets."
        )

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model=selected_model,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.7,
            max_output_tokens=2500
        )
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    return response.text

# =====================================
# 10. GENERATE RESPONSE
# =====================================

if st.button("Generate response"):

    if not name.strip():
        st.warning("Please enter your name.")

    elif not introduction.strip():
        st.warning("Please enter your self introduction.")

    else:

        prompt = f"""
You are an experienced technical interviewer
with 10 years of industry experience.

Generate exactly 5 technical interview questions
with detailed answers.

CANDIDATE PROFILE:

Name: {name}
Year: {year}
College: {college}
Self Introduction: {introduction}

JOB ROLE:
{role}

DIFFICULTY LEVEL:
{difficulty}

PROJECT TITLE:
{project_title}

PROJECT DESCRIPTION:
{project_description}

INSTRUCTIONS:

1. Generate exactly 5 questions.
2. Match the selected job role.
3. Follow the selected difficulty.
4. Give an answer for every question.
5. Use simple explanations and practical examples.
6. Include project-based questions if project details exist.
7. Make questions useful for real technical interviews.

FORMAT:

Question 1:
Answer:

Question 2:
Answer:

Continue until Question 5.
"""

        try:

            with st.spinner(
                "🤖 Gemini is generating your interview questions..."
            ):

                output = generate_response(
                    prompt,
                    model_ids[model_choice]
                )

            st.success(
                "Interview questions generated successfully!"
            )

            st.subheader("🎯 Your Interview Questions")

            st.markdown(output)

            st.download_button(
                "📥 Download Questions",
                data=output,
                file_name="interview_questions.txt",
                mime="text/plain"
            )

        except Exception as e:

            st.error(f"Generation failed: {e}")

# =====================================
# 11. FOOTER
# =====================================

st.divider()

st.caption(
    "Developed by Muneera Begam | "
    "AI Interview Assistant"
)


