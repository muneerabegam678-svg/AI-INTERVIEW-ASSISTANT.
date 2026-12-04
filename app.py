
import streamlit as st
from openai import OpenAI
from google import genai

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================
# CLEAN PROFESSIONAL DESIGN
# =====================================

st.markdown("""
<style>
.stApp {
    background: #101323;
    color: #ffffff;
}

[data-testid="stSidebar"] {
    background: #191b30;
    border-right: 1px solid #41435d;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* TITLE DESIGN */

.hero {
    background: linear-gradient(120deg, #25203f, #183548);
    border: 1px solid #716398;
    border-radius: 16px;
    padding: 38px 15px;
    text-align: center;
    margin-bottom: 35px;
}

.hero-title {
    color: #aaf4eb;
    font-size: clamp(25px, 4vw, 42px);
    font-weight: 900;
    letter-spacing: 1.5px;
    margin-bottom: 15px;
}

.creator {
    color: #ffffff;
    font-size: 22px;
    font-weight: 900;
    letter-spacing: 1.5px;
    text-shadow: 0 0 12px #a77de9;
}

.tagline {
    color: #c8cbe0;
    font-size: 14px;
    margin-top: 13px;
}

/* SECTION HEADINGS */

.section-heading {
    color: #a8eee5;
    font-size: 21px;
    font-weight: 800;
    margin: 22px 0 15px;
}

/* SIDEBAR */

[data-testid="stExpander"] {
    border: 1px solid #494665;
    border-radius: 12px;
    background: #1c2035;
}

/* INPUTS */

.stTextInput input,
.stTextArea textarea {
    background: #20243a;
    color: white;
    border-radius: 9px;
}

/* BUTTONS */

.stButton > button {
    min-height: 50px;
    border-radius: 12px;
    border: 1px solid #8b78c6;
    background: linear-gradient(100deg, #6850a4, #247f91);
    color: white;
    font-size: 16px;
    font-weight: 800;
    transition: .25s;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 18px #7862b855;
    color: white;
}

/* MODEL CARDS */

.ai-card {
    background: #1c2035;
    border: 1px solid #555173;
    border-radius: 14px;
    padding: 20px;
    min-height: 120px;
}

.ai-card h3 {
    color: #b9eae9;
}

.ai-card p {
    color: #c6c7da;
}

/* FOOTER */

.footer {
    text-align: center;
    padding: 25px;
    margin-top: 35px;
    border-top: 1px solid #41415e;
    color: #c4c6d9;
}

.footer strong {
    font-size: 19px;
    color: #ffffff;
    font-weight: 900;
    letter-spacing: 1px;
}
</style>
""", unsafe_allow_html=True)


# =====================================
# MAIN TITLE
# =====================================

st.markdown(
    '<div class="hero"><div class="hero-title">AI INTERVIEW ASSISTANT</div><div class="creator">CREATED BY MUNEERA BEGAM</div><div class="tagline">Prepare Smart • Practice Better • Shine Brighter</div></div>',
    unsafe_allow_html=True
)


# =====================================
# SIDEBAR - PROFILE
# =====================================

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
        "College Name",
        placeholder="Enter college name"
    )

    introduction = st.text_area(
        "Self Introduction",
        placeholder="Tell us about yourself..."
    )


# =====================================
# SIDEBAR - PROJECT
# =====================================

with st.sidebar.expander("🧬 PROJECT DESCRIPTION", expanded=False):

    project_title = st.text_input(
        "Project Title",
        placeholder="Enter project title"
    )

    project_description = st.text_area(
        "Project Description",
        placeholder="Describe your project and technologies..."
    )


# =====================================
# AI MODEL SELECTION
# =====================================

st.sidebar.markdown("---")
st.sidebar.markdown("### 🧠 SELECT AI MODEL")

model_choice = st.sidebar.radio(
    "Choose your AI model:",
    [
        "🫧 gemini-2.5-flash-lite",
        "🪐 Qwen3 32B"
    ]
)


# =====================================
# JOB ROLE AND DIFFICULTY
# =====================================

st.markdown(
    '<div class="section-heading">💼 JOB ROLE & INTERVIEW LEVEL</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    job_role = st.selectbox(
        "Select Job Role",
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
    difficulty = st.selectbox(
        "Select Difficulty Level",
        ["Beginner", "Intermediate", "Advanced"]
    )


# =====================================
# AI MODEL CARDS
# =====================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">✦ AVAILABLE AI MODELS</div>',
    unsafe_allow_html=True
)

c1, c2 = st.columns(2)

with c1:
    st.markdown("""
    <div class="ai-card">
        <h3>🫧 gemini-2.5-flash-lite </h3>
        <p>AI-powered interview preparation</p>
        <small>Gemini 2.5 Flash-Lite</small>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="ai-card">
        <h3>🪐 qwen </h3>
        <p>Technical reasoning and coding practice</p>
        <small>Qwen3 32B</small>
    </div>
    """, unsafe_allow_html=True)


# =====================================
# AI GENERATION FUNCTION
# =====================================

def generate_response(prompt, selected_model):

    system_instruction = """
    You are a professional technical interviewer.

    Generate exactly FIVE technical interview questions
    with clear and accurate answers.

    Match the candidate's job role, academic background,
    project details and selected difficulty.

    Include practical and real-world interview questions.
    Do not generate more or fewer than five questions.

    Format:
    Question 1:
    Answer:
    Continue until Question 5.
    """

    if selected_model == "🫧 Google Gemini":

        api_key = st.secrets.get("GEMINI_API_KEY")

        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY is missing in Streamlit Secrets."
            )

        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=prompt,
            config={
                "system_instruction": system_instruction,
                "temperature": 0.7,
                "max_output_tokens": 2500
            }
        )

        result = response.text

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
                "X-Title": "AI Interview Assistant"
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
        raise ValueError("Invalid AI model selected.")

    if not result:
        raise ValueError("Empty response received from AI.")

    return result


# =====================================
# GENERATE INTERVIEW
# =====================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">✦ GENERATE YOUR INTERVIEW</div>',
    unsafe_allow_html=True
)

if st.button(
    "GENERATE MY INTERVIEW",
    use_container_width=True
):

    if not name.strip():
        st.warning("Please enter your name in Your Profile.")

    elif not introduction.strip():
        st.warning("Please enter your self introduction.")

    else:

        prompt = f"""
        Generate exactly FIVE technical interview questions
        with answers for this candidate.

        CANDIDATE PROFILE:
        Name: {name}
        Academic Year: {year}
        College: {college}
        Self Introduction: {introduction}

        JOB ROLE:
        {job_role}

        DIFFICULTY LEVEL:
        {difficulty}

        PROJECT TITLE:
        {project_title}

        PROJECT DESCRIPTION:
        {project_description}

        REQUIREMENTS:
        1. Generate exactly five questions and answers.
        2. Match the selected job role.
        3. Match the selected difficulty.
        4. Consider the candidate's academic background.
        5. Include project-based questions if details exist.
        6. Include real-world technical questions.
        7. Explain every answer clearly.
        8. Do not generate more or fewer than five questions.
        """

        try:

            with st.spinner(
                "Preparing your personalized interview..."
            ):

                output = generate_response(
                    prompt,
                    model_choice
                )

            st.success("Interview generated successfully!")

            st.markdown("---")

            st.markdown(
                '<div class="section-heading">YOUR INTERVIEW QUESTIONS</div>',
                unsafe_allow_html=True
            )

            with st.container(border=True):
                st.markdown(output)

            st.download_button(
                label="DOWNLOAD INTERVIEW QUESTIONS",
                data=output,
                file_name="AI_Interview_Assistant.txt",
                mime="text/plain",
                use_container_width=True
            )

        except Exception as e:
            st.error(f"Generation failed: {str(e)}")


# =====================================
# FOOTER
# =====================================

st.markdown(
    '<div class="footer"><strong>AI INTERVIEW ASSISTANT</strong><br><br>CREATED BY MUNEERA BEGAM</div>',
    unsafe_allow_html=True
)
