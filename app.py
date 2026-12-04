
import streamlit as st
from groq import Groq
from openai import OpenAI

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI INTERVIEW ASSIST",
    page_icon="💛",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>
    .main-title {
        text-align: center;
        font-size: 42px;
        font-weight: bold;
        color: white;
        margin-top: 35px;
    }

    .creator {
        text-align: center;
        color: #999999;
        margin-bottom: 30px;
    }

    .stButton button {
        border-radius: 10px;
        height: 45px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. SIDEBAR
# ==========================================

st.sidebar.title("💛 AI INTERVIEW ASSIST")

# TAB 1 - YOUR PROFILE

with st.sidebar.expander("👤 Your Profile", expanded=False):

    name = st.text_input(
        "Name",
        placeholder="Enter your name"
    )

    year = st.selectbox(
        "Year",
        [
            "1st Year",
            "2nd Year",
            "3rd Year",
            "4th Year"
        ]
    )

    college = st.text_input(
        "College",
        placeholder="Enter college name"
    )

    introduction = st.text_area(
        "Self Introduction",
        placeholder="Introduce yourself..."
    )

# TAB 2 - PROJECT DESCRIPTION

with st.sidebar.expander(
    "📋 Project_Description",
    expanded=False
):

    project_title = st.text_input(
        "Project Title",
        placeholder="Enter project title"
    )

    project_description = st.text_area(
        "Project Description",
        placeholder="Explain your project, technologies and working..."
    )

# ==========================================
# 4. AI MODEL RADIO BUTTON
# ==========================================

st.sidebar.divider()

st.sidebar.subheader("AI_MODEL 🤖")

model_choice = st.sidebar.radio(
    "Select AI Model",
    [
        "OPEN_AI - GPT-4.1",
        "OPEN_AI - GPT-4.1 Mini",
        "QWEN_AI - Qwen 3.8 27B"
    ],
    label_visibility="collapsed"
)

# ==========================================
# 5. MAIN PAGE TITLE
# ==========================================

st.markdown(
    '<div class="main-title">AI INTERVIEW ASSIST 💛</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="creator">Created by MUNEERA BEGAM</div>',
    unsafe_allow_html=True
)

# ==========================================
# 6. JOB ROLE DROPDOWN
# ==========================================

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

# ==========================================
# 7. DIFFICULTY DROPDOWN
# ==========================================

difficulty = st.selectbox(
    "Level 🧑‍💻",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

# ==========================================
# 8. API CONNECTION
# ==========================================

def generate_response(prompt, selected_model):

    if selected_model == "OPEN_AI - GPT-4.1":

        api_key = st.secrets.get("OPENAI_API_KEY")

        if not api_key:
            raise ValueError("OpenAI API key is missing.")

        client = OpenAI(api_key=api_key)

        model = "gpt-4.1"

    elif selected_model == "OPEN_AI - GPT-4.1 Mini":

        api_key = st.secrets.get("OPENAI_API_KEY")

        if not api_key:
            raise ValueError("OpenAI API key is missing.")

        client = OpenAI(api_key=api_key)

        model = "gpt-4.1-mini"

    else:

        api_key = st.secrets.get("GROQ_API_KEY")

        if not api_key:
            raise ValueError("Groq API key is missing.")

        client = Groq(api_key=api_key)

        model = "qwen/qwen3.8-27b"

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": """
                You are an experienced technical interviewer
                with 10 years of industry experience.

                Generate meaningful technical interview
                questions and accurate answers.
                """
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7,
        max_tokens=2500
    )

    return response.choices[0].message.content


# ==========================================
# 9. GENERATE RESPONSE BUTTON
# ==========================================

if st.button("Generate response"):

    if not name.strip():

        st.warning("Please enter your name in Your Profile.")

    elif not introduction.strip():

        st.warning("Please enter your self introduction.")

    else:

        # Include difficulty and role in prompt

        prompt = f"""
        Generate 5 technical interview questions
        with answers.

        Candidate Details:
        Name: {name}
        Year: {year}
        College: {college}
        Introduction: {introduction}

        Project Title: {project_title}
        Project Description: {project_description}

        Job Role: {role}

        Difficulty Level: {difficulty}

        Instructions:

        1. Generate exactly 5 interview questions.
        2. Questions must match the selected job role.
        3. Follow the selected difficulty level.
        4. Provide answers for every question.
        5. Explain answers clearly.
        6. Include practical examples.
        7. Include project-related questions if
           project details are provided.
        8. Make questions suitable for real interviews.

        Format:

        Question 1:
        Answer:

        Question 2:
        Answer:
        """

        try:

            # LOADING SPINNER

            with st.spinner(
                "🤖 Generating your interview questions..."
            ):

                output = generate_response(
                    prompt,
                    model_choice
                )

            # DISPLAY OUTPUT

            st.success("Response generated successfully!")

            st.subheader("🎯 Interview Questions")

            st.markdown(output)

            st.download_button(
                "📥 Download Questions",
                data=output,
                file_name="interview_questions.txt",
                mime="text/plain"
            )

        except Exception as e:

            st.error(f"Error: {e}")

# ==========================================
# 10. FOOTER
# ==========================================

st.divider()

st.caption(
    "Developed by Muneera Begam | AI Interview Assistant"
)

