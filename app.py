
import streamlit as st
from openai import OpenAI

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------
st.set_page_config(
    page_title="AI Interview Studio",
    page_icon="🪄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------
# CUSTOM CSS
# --------------------------------
st.markdown("""
<style>
.stApp {
    background-color: #10131c;
    color: white;
}

h1, h2, h3 {
    color: #f5eaff;
}

.stButton > button {
    background: linear-gradient(90deg, #8e44ad, #3498db);
    color: white;
    border-radius: 12px;
    border: none;
    height: 48px;
    font-weight: bold;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #3498db, #8e44ad);
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #191d2b;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# SIDEBAR
# --------------------------------
st.sidebar.markdown("# 𓆩🪄 AI INTERVIEW STUDIO 𓆪")
st.sidebar.markdown("---")

# TAB 1 - YOUR PROFILE
with st.sidebar.expander("🪞 YOUR PROFILE", expanded=True):

    name = st.text_input(
        "Your Name",
        placeholder="Enter your name"
    )

    year = st.selectbox(
        "🎓 Academic Year",
        ["1st Year", "2nd Year", "3rd Year", "4th Year"]
    )

    college = st.text_input(
        "🏛️ College Name",
        placeholder="Enter your college"
    )

    introduction = st.text_area(
        "✍️ Self Introduction",
        placeholder="Introduce yourself..."
    )


# TAB 2 - PROJECT DESCRIPTION
with st.sidebar.expander("🧬 PROJECT DESCRIPTION", expanded=False):

    project_title = st.text_input(
        "Project Title",
        placeholder="Enter your project title"
    )

    project_description = st.text_area(
        "Project Description",
        placeholder="Explain your project and technologies used..."
    )


# --------------------------------
# AI MODEL SELECTION
# --------------------------------
st.sidebar.markdown("---")
st.sidebar.markdown("### 🧠 SELECT AI MODEL")

model_choice = st.sidebar.radio(
    "Choose your AI model:",
    [
        "🪷 OPENAI - GPT-4.1",
        "🫧 OPENAI - GPT-4.1 MINI",
        "🪐 QWEN - QWEN3 32B"
    ]
)


# --------------------------------
# AI RESPONSE FUNCTION
# --------------------------------
def generate_response(prompt, selected_model):

    # OPENAI GPT-4.1
    if selected_model == "🪷 OPENAI - GPT-4.1":

        api_key = st.secrets.get("OPENAI_API_KEY")

        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY is missing in Streamlit Secrets."
            )

        client = OpenAI(
            api_key=api_key,
            timeout=60.0
        )

        model_name = "gpt-4.1"

    # OPENAI GPT-4.1 MINI
    elif selected_model == "🫧 OPENAI - GPT-4.1 MINI":

        api_key = st.secrets.get("OPENAI_API_KEY")

        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY is missing in Streamlit Secrets."
            )

        client = OpenAI(
            api_key=api_key,
            timeout=60.0
        )

        model_name = "gpt-4.1-mini"

    # QWEN MODEL THROUGH OPENROUTER
    elif selected_model == "🪐 QWEN - QWEN3 32B":

        api_key = st.secrets.get("OPENROUTER_API_KEY")

        if not api_key:
            raise ValueError(
                "OPENROUTER_API_KEY is missing in Streamlit Secrets."
            )

        client = OpenAI(
            api_key=api_key,
            base_url="https://openrouter.ai/api/v1",
            timeout=90.0,
            default_headers={
                "X-Title": "AI Interview Studio"
            }
        )

        model_name = "qwen/qwen3-32b"

    else:
        raise ValueError("Please select a valid AI model.")

    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {
                "role": "system",
                "content": """
                You are a professional technical interviewer.
                Generate relevant, accurate and practical
                interview questions and answers.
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

    result = response.choices[0].message.content

    if not result:
        raise ValueError("The AI model returned an empty response.")

    return result


# --------------------------------
# MAIN PAGE
# --------------------------------
st.markdown(
    "<h1 style='text-align:center;'>𓆩🪄 AI INTERVIEW STUDIO 𓆪</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;'>"
    "Your Personal AI-Powered Interview Preparation Assistant"
    "</p>",
    unsafe_allow_html=True
)

st.markdown("---")

# JOB ROLE DROPDOWN
st.markdown("### 💼 JOB ROLE")

job_role = st.selectbox(
    "Select your desired job role:",
    [
        "Python Developer",
        "Java Developer",
        "Data Analyst",
        "AI Engineer",
        "Machine Learning Engineer",
        "Full Stack Developer",
        "Data Scientist",
        "Software Engineer"
    ]
)


# DIFFICULTY DROPDOWN
st.markdown("### 🎚️ DIFFICULTY LEVEL")

difficulty = st.selectbox(
    "Select interview difficulty:",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

st.markdown("---")


# --------------------------------
# GENERATE INTERVIEW BUTTON
# --------------------------------
if st.button("✨ Generate My Interview", use_container_width=True):

    if not name.strip():
        st.warning("🪞 Please enter your name in Your Profile.")

    elif not introduction.strip():
        st.warning("✍️ Please enter your self introduction.")

    else:

        # PROMPT INCLUDING ALL DETAILS
        prompt = f"""
        Generate exactly 5 technical interview questions
        and answers for the candidate.

        CANDIDATE PROFILE:
        Name: {name}
        Academic Year: {year}
        College: {college}
        Self Introduction: {introduction}

        JOB ROLE:
        {job_role}

        DIFFICULTY LEVEL:
        {difficulty}

        PROJECT DETAILS:
        Project Title: {project_title}
        Project Description: {project_description}

        INSTRUCTIONS:

        1. Generate exactly 5 interview questions.
        2. Provide a clear answer for every question.
        3. Match all questions to the selected job role.
        4. Follow the selected difficulty level: {difficulty}.
        5. Use the candidate's profile and academic background.
        6. Include project-related questions if project details
           are provided.
        7. Make the answers technically correct and easy to understand.
        8. Include practical and real-world interview questions.
        9. Do not generate more or fewer than 5 questions.

        OUTPUT FORMAT:

        Question 1:
        Answer:

        Question 2:
        Answer:

        Continue until Question 5.
        """

        try:

            with st.spinner(
                "🪄 Your AI interview is being prepared..."
            ):

                output = generate_response(
                    prompt,
                    model_choice
                )

            st.success("🦋 Interview generated successfully!")

            st.markdown("---")

            st.markdown("### 💎 YOUR INTERVIEW QUESTIONS")

            st.markdown(output)

            st.markdown("---")

            # DOWNLOAD BUTTON
            st.download_button(
                label="🧾 Download My Interview",
                data=output,
                file_name="AI_Interview_Questions.txt",
                mime="text/plain",
                use_container_width=True
            )

        except Exception as e:

            st.error(
                f"⚠️ Interview generation failed: {str(e)}"
            )


# --------------------------------
# FOOTER
# --------------------------------
st.markdown("---")

st.markdown(
    "<p style='text-align:center;'>"
    "Crafted with 🪄 by Muneera Begam"
    "</p>",
    unsafe_allow_html=True
)


 
            
