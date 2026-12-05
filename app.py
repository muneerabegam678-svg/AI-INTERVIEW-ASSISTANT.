
import streamlit as st
from openai import OpenAI
from google import genai

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at 90% 10%, #172e43, transparent 35%), #101323;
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

.section-heading {
    color: #a8eee5;
    font-size: 21px;
    font-weight: 800;
    margin: 22px 0 15px;
}

[data-testid="stExpander"] {
    border: 1px solid #494665;
    border-radius: 12px;
    background: #1c2035;
}

.stTextInput input,
.stTextArea textarea {
    background: #20243a;
    color: white;
    border-radius: 9px;
}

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


# ==========================================
# 3. MAIN TITLE
# ==========================================

header_html = '<div class="hero"><div class="hero-title">AI INTERVIEW ASSISTANT</div><div class="creator">CREATED BY MUNEERA BEGAM</div><div class="tagline">Prepare Smart • Practice Better • Shine Brighter</div></div>'

st.markdown(header_html, unsafe_allow_html=True)


# ==========================================
# 4. YOUR PROFILE - PRE-FILLED
# ==========================================

with st.sidebar.expander("🪞 MY PORTFOLIO", expanded=True):

    name = st.text_input(
        "Name",
        value="Muneera Begam M"
    )

    year = st.selectbox(
        "Academic Year",
        ["1st Year", "2nd Year", "3rd Year", "4th Year"],
        index=2
    )

    college = st.text_input(
        "College Name",
        value="Sethu Institute of Technology"
    )

    introduction = st.text_area(
        "Self Introduction",
        value=(
            "I am Muneera Begam, a B.Tech Artificial Intelligence "
            "and Data Science student. I am interested in Artificial "
            "Intelligence, Machine Learning, Python programming and "
            "Data Science. I enjoy learning new technologies and "
            "developing practical projects. My short-term goal is "
            "to get placed in a reputed MNC, and my long-term goal "
            "is to become an AI Engineer."
        ),
        height=180
    )


# ==========================================
# 5. PROJECT DETAILS - PRE-FILLED
# ==========================================

with st.sidebar.expander(
    "🧬 PROJECT DESCRIPTION",
    expanded=False
):

    project_title = st.text_input(
        "Project Title",
        value="AI Interview Assistant"
    )

    project_description = st.text_area(
        "Project Description",
        value=(
            "AI Interview Assistant is an intelligent web-based "
            "application designed to help students prepare for "
            "technical interviews. Users can enter their profile "
            "and project details, select a job role and difficulty "
            "level, and choose an AI model. The application uses "
            "Google Gemini and Qwen to generate five personalized "
            "interview questions with answers. Users can also "
            "download the generated questions for future practice."
        ),
        height=220
    )


# ==========================================
# 6. AI MODEL SELECTION
# ==========================================

st.sidebar.markdown("---")
st.sidebar.markdown("### 🧠 SELECT AI MODEL")

model_choice = st.sidebar.radio(
    "Choose your AI model:",
    [
        "🫧 Gemini 3.5 Flash-Lite",
        "🪐 Qwen3 32B"
    ]
)


# ==========================================
# 7. JOB ROLE AND DIFFICULTY
# ==========================================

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


# ==========================================
# 8. AVAILABLE AI MODELS
# ==========================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">✦ AVAILABLE AI MODELS</div>',
    unsafe_allow_html=True
)

c1, c2 = st.columns(2)

with c1:
    st.markdown("""
    <div class="ai-card">
        <h3>🫧 GEMINI 3.5 FLASH-LITE</h3>
        <p>AI-powered interview preparation</p>
        <small>Google AI</small>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="ai-card">
        <h3>🪐 QWEN3 32B</h3>
        <p>Technical reasoning and coding practice</p>
        <small>OpenRouter AI</small>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# 9. AI GENERATION FUNCTION
# ==========================================

def generate_response(prompt, selected_model):

    system_instruction = """
    You are a professional technical interviewer.

    Generate exactly FIVE technical interview questions
    with clear, accurate and practical answers.

    Match the candidate's job role, academic background,
    project details and selected difficulty.

    Include practical real-world interview questions.

    Do not generate more or fewer than five questions.

    Format:

    Question 1:
    Answer:

    Question 2:
    Answer:

    Continue until Question 5.
    """

    # GEMINI

    if selected_model == "🫧 Gemini 3.5 Flash-Lite":

        api_key = st.secrets.get("GEMINI_API_KEY")

        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY is missing in Streamlit Secrets."
            )

        client = genai.Client(
            api_key=api_key,
            http_options={"timeout": 120000}
        )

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

    # QWEN

    elif selected_model == "🪐 Qwen3 32B":

        api_key = st.secrets.get("OPENROUTER_API_KEY")

        if not api_key:
            raise ValueError(
                "OPENROUTER_API_KEY is missing in Streamlit Secrets."
            )

        client = OpenAI(
            api_key=api_key,
            base_url="https://openrouter.ai/api/v1",
            timeout=120.0,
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
        raise ValueError("The AI model returned an empty response.")

    return result


# ==========================================
# 10. GENERATE INTERVIEW
# ==========================================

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
                '<div class="section-heading">💎 YOUR INTERVIEW QUESTIONS</div>',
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


# ==========================================
# 11. FOOTER
# ==========================================

st.markdown(
    '<div class="footer"><strong>AI INTERVIEW ASSISTANT</strong><br><br>CREATED BY MUNEERA BEGAM</div>',
    unsafe_allow_html=True
)
