
import streamlit as st
from openai import OpenAI
from google import genai

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="AURORA | AI Interview Studio",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# UNIQUE AURORA DESIGN
# ==========================================
st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(ellipse at 10% 5%, #292052 0%, transparent 38%),
        radial-gradient(ellipse at 90% 80%, #123b49 0%, transparent 38%),
        #0b1020;
    color: #f4f5ff;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #17172e, #101d2b);
    border-right: 1px solid #45416b;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

.hero {
    padding: 35px 25px;
    border: 1px solid #6557a5;
    border-radius: 24px;
    background: linear-gradient(120deg,
        rgba(107, 75, 180, .25),
        rgba(35, 175, 178, .13),
        rgba(233, 105, 169, .12));
    text-align: center;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 43px;
    font-weight: 850;
    background: linear-gradient(90deg, #d9b7ff, #77f2e2, #ffb9dc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero p {
    color: #c7c6e5;
    font-size: 16px;
}

.section-title {
    color: #a9f4e8;
    font-size: 21px;
    font-weight: 750;
    margin-top: 18px;
}

.stButton > button {
    width: 100%;
    min-height: 52px;
    border-radius: 14px;
    border: 1px solid #a88aff;
    background: linear-gradient(100deg, #7652c8, #268f9e);
    color: white;
    font-weight: 750;
    font-size: 16px;
    transition: .25s;
}

.stButton > button:hover {
    border-color: #9ffff0;
    color: white;
    transform: translateY(-2px);
    box-shadow: 0 5px 25px #3b9eaa55;
}

[data-testid="stExpander"] {
    border: 1px solid #484568;
    border-radius: 13px;
    background: rgba(255,255,255,.035);
}

[data-testid="stMetric"] {
    background: rgba(255,255,255,.05);
    border: 1px solid #49456c;
    padding: 15px;
    border-radius: 14px;
}

div[data-baseweb="select"] > div {
    background-color: #20263a;
}

.stTextInput input, .stTextArea textarea {
    background-color: #20263a;
    color: white;
    border-radius: 10px;
}

.result-card {
    padding: 24px;
    background: linear-gradient(140deg,
        rgba(100,80,160,.16),
        rgba(35,150,155,.10));
    border: 1px solid #5c598c;
    border-radius: 20px;
}

.footer {
    text-align: center;
    color: #9eabc9;
    padding: 25px;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR - PROFILE
# ==========================================
st.sidebar.markdown("# 🌌 AURORA AI")
st.sidebar.caption("YOUR PERSONAL INTERVIEW COMPANION")
st.sidebar.markdown("---")

with st.sidebar.expander("🪞 YOUR PROFILE", expanded=True):

    name = st.text_input(
        "Name",
        placeholder="Enter your name"
    )

    year = st.selectbox(
        "Academic Year",
        ["1st Year", "2nd Year", "3rd Year", "4th Year"]
    )

    college = st.text_input(
        "College",
        placeholder="Enter college name"
    )

    introduction = st.text_area(
        "Self Introduction",
        placeholder="Tell us about yourself..."
    )


# ==========================================
# SIDEBAR - PROJECT DETAILS
# ==========================================
with st.sidebar.expander("🧬 PROJECT LAB", expanded=False):

    project_title = st.text_input(
        "Project Title",
        placeholder="Your project name"
    )

    project_description = st.text_area(
        "Project Description",
        placeholder="Describe your project and technologies..."
    )


st.sidebar.markdown("---")
st.sidebar.markdown("### 🧠 AI ENGINE")

model_choice = st.sidebar.radio(
    "Choose your AI model",
    [
        "🫧 Google Gemini",
        "🪐 Qwen3 32B"
    ]
)

st.sidebar.markdown("---")
st.sidebar.success("SYSTEM READY")
st.sidebar.caption("Powered by Gemini & Qwen")


# ==========================================
# AI GENERATION FUNCTION
# ==========================================
def generate_response(prompt, selected_model):

    system_instruction = """
    You are an experienced technical interviewer.

    Generate exactly five interview questions with answers.
    Questions must match the candidate's job role,
    academic level, selected difficulty and project details.

    Give technically correct, practical and easy-to-understand
    answers.

    Format the response clearly using:
    Question 1
    Answer
    Question 2
    Answer

    Continue until Question 5.
    """

    # GOOGLE GEMINI
    if selected_model == "🫧 Google Gemini":

        api_key = st.secrets.get("GEMINI_API_KEY")

        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY is missing in Streamlit Secrets."
            )

        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config={
                "system_instruction": system_instruction,
                "temperature": 0.7,
                "max_output_tokens": 2500
            }
        )

        result = response.text

    # QWEN THROUGH OPENROUTER
    elif selected_model == "🪐 Qwen3 32B":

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
                "X-Title": "Aurora AI Interview Studio"
            }
        )

        response = client.chat.completions.create(
            model="qwen/qwen3-32b",
            messages=[
                {
                    "role": "system",
                    "content": system_instruction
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

    else:
        raise ValueError("Invalid AI model selection.")

    if not result:
        raise ValueError("The AI model returned an empty response.")

    return result


# ==========================================
# MAIN HERO SECTION
# ==========================================
st.markdown("""
<div class="hero">
    <h1>✦ AURORA AI ✦</h1>
    <p>Discover your potential. Prepare for your future.</p>
    <p>✧ Intelligent Interview Preparation Studio ✧</p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# JOB ROLE AND DIFFICULTY
# ==========================================
col1, col2 = st.columns(2)

with col1:
    st.markdown(
        '<div class="section-title">💼 TARGET CAREER</div>',
        unsafe_allow_html=True
    )

    job_role = st.selectbox(
        "Choose your desired job role",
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

with col2:
    st.markdown(
        '<div class="section-title">🎚️ CHALLENGE LEVEL</div>',
        unsafe_allow_html=True
    )

    difficulty = st.selectbox(
        "Choose interview difficulty",
        [
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    )


st.markdown("---")


# ==========================================
# MODEL INFORMATION
# ==========================================
st.markdown(
    '<div class="section-title">✧ SELECT YOUR AI ENGINE</div>',
    unsafe_allow_html=True
)

model_col1, model_col2 = st.columns(2)

with model_col1:
    st.markdown("""
    <div class="result-card">
        <h3>🫧 Gemini</h3>
        <p>Fast AI-powered interview preparation</p>
        <small>Google Gemini 3.5 Flash-Lite</small>
    </div>
    """, unsafe_allow_html=True)

with model_col2:
    st.markdown("""
    <div class="result-card">
        <h3>🪐 Qwen</h3>
        <p>Technical reasoning and coding practice</p>
        <small>Qwen3 32B via OpenRouter</small>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# GENERATE INTERVIEW QUESTIONS
# ==========================================
st.markdown("")
generate_button = st.button(
    "✦ CREATE MY INTERVIEW ✦",
    use_container_width=True
)

if generate_button:

    if not name.strip():
        st.warning("Please enter your name in Your Profile.")

    elif not introduction.strip():
        st.warning("Please enter your self introduction.")

    else:

        prompt = f"""
        Create exactly 5 technical interview questions
        with answers for this candidate.

        CANDIDATE PROFILE:
        Name: {name}
        Academic Year: {year}
        College: {college}
        Self Introduction: {introduction}

        TARGET JOB ROLE:
        {job_role}

        SELECTED DIFFICULTY:
        {difficulty}

        PROJECT TITLE:
        {project_title}

        PROJECT DESCRIPTION:
        {project_description}

        REQUIREMENTS:
        1. Generate exactly 5 questions with answers.
        2. Match the selected job role.
        3. Match the selected difficulty: {difficulty}.
        4. Consider the candidate's academic background.
        5. Include project-based questions if project details exist.
        6. Include practical and real-world interview questions.
        7. Explain answers clearly and accurately.
        8. Do not generate more or fewer than 5 questions.

        OUTPUT FORMAT:
        Question 1:
        Answer:

        Question 2:
        Answer:

        Continue until Question 5.
        """

        try:

            with st.spinner(
                "✧ Aurora is preparing your interview..."
            ):

                output = generate_response(
                    prompt,
                    model_choice
                )

            st.success("✦ YOUR INTERVIEW IS READY!")

            st.markdown("---")

            st.markdown(
                '<div class="section-title">💎 YOUR INTERVIEW COLLECTION</div>',
                unsafe_allow_html=True
            )

            with st.container(border=True):

                st.markdown(output)

            st.download_button(
                label="⬇ DOWNLOAD INTERVIEW",
                data=output,
                file_name="Aurora_Interview_Questions.txt",
                mime="text/plain",
                use_container_width=True
            )

        except Exception as e:

            st.error(f"Interview generation failed: {str(e)}")


# ==========================================
# FOOTER
# ==========================================
st.markdown("""
<div class="footer">
    ✦ Designed with creativity & intelligence ✦<br><br>
    AURORA AI INTERVIEW STUDIO<br>
    Crafted by Muneera Begam
</div>
""", unsafe_allow_html=True)


