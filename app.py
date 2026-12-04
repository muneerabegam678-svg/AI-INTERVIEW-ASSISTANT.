
import streamlit as st
import textwrap
from openai import OpenAI
from google import genai

# ============================================
# 1. PAGE CONFIGURATION
# ============================================

st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="🦋",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# 2. MAGICAL CSS
# ============================================

CSS = """
<style>

.stApp {
    background:
        radial-gradient(ellipse at 10% 10%, #34204f 0%, transparent 35%),
        radial-gradient(ellipse at 90% 80%, #123c50 0%, transparent 38%),
        #0b0b19;
    color: #ffffff;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1c1630, #101d2c);
    border-right: 1px solid #65518c;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* HERO SECTION */

.hero {
    position: relative;
    overflow: hidden;
    text-align: center;
    padding: 40px 20px;
    border-radius: 25px;
    border: 1px solid #8063ad;
    background: linear-gradient(
        125deg,
        rgba(103, 63, 150, .35),
        rgba(21, 100, 119, .25),
        rgba(116, 54, 105, .30)
    );
    box-shadow: 0 0 35px rgba(149, 105, 220, .18);
    margin-bottom: 25px;
}

.magic-trigger {
    display: block;
    cursor: pointer;
    list-style: none;
    outline: none;
}

.magic-trigger::-webkit-details-marker {
    display: none;
}

.hero-title {
    font-size: clamp(26px, 5vw, 45px);
    font-weight: 950;
    letter-spacing: 2px;
    background: linear-gradient(
        90deg,
        #f2d2ff,
        #8ff6ed,
        #f6b9df,
        #f2d2ff
    );
    background-size: 250% auto;
    color: transparent;
    background-clip: text;
    -webkit-background-clip: text;
    animation: titleGlow 5s linear infinite;
}

@keyframes titleGlow {
    to {
        background-position: 250% center;
    }
}

.creator {
    color: #ffffff;
    font-size: 21px;
    font-weight: 950;
    letter-spacing: 2px;
    margin-top: 12px;
    text-shadow: 0 0 15px #a67aff;
}

.tagline {
    color: #d2c6e9;
    font-size: 15px;
    margin-top: 12px;
}

.magic-hint {
    color: #c9b6ed;
    font-size: 12px;
    margin-top: 15px;
}

/* BUTTERFLY ANIMATION */

.magic-stage {
    position: relative;
    height: 0;
    overflow: hidden;
    transition: height .5s ease;
}

.magic-stage span {
    position: absolute;
    bottom: -35px;
    font-size: 27px;
    opacity: 0;
}

.hero details[open] .magic-stage {
    height: 145px;
}

.hero details[open] .magic-stage span {
    animation: flyButterfly 3s ease-out forwards;
}

.magic-stage span:nth-child(1) {
    left: 8%;
}

.magic-stage span:nth-child(2) {
    left: 24%;
    animation-delay: .2s !important;
}

.magic-stage span:nth-child(3) {
    left: 43%;
    animation-delay: .4s !important;
}

.magic-stage span:nth-child(4) {
    left: 62%;
    animation-delay: .1s !important;
}

.magic-stage span:nth-child(5) {
    left: 82%;
    animation-delay: .3s !important;
}

@keyframes flyButterfly {
    0% {
        transform: translateY(0) rotate(0deg) scale(.5);
        opacity: 0;
    }

    20% {
        opacity: 1;
    }

    50% {
        transform: translateY(-75px) rotate(25deg) scale(1.2);
    }

    100% {
        transform: translateY(-145px) rotate(-25deg) scale(.8);
        opacity: 0;
    }
}

/* SECTION HEADINGS */

.section-heading {
    color: #b9f5ed;
    font-size: 21px;
    font-weight: 850;
    margin: 22px 0 12px;
}

/* BUTTON */

.stButton > button {
    min-height: 52px;
    border-radius: 15px;
    border: 1px solid #a98bff;
    background: linear-gradient(100deg, #7548bd, #168e9e);
    color: white;
    font-weight: 850;
    font-size: 16px;
    transition: all .3s ease;
}

.stButton > button:hover {
    transform: translateY(-3px) scale(1.01);
    box-shadow: 0 0 25px #9d79f0;
    border-color: #b5fff5;
    color: white;
}

/* EXPANDERS */

[data-testid="stExpander"] {
    border: 1px solid #665584;
    border-radius: 15px;
    background: rgba(255,255,255,.035);
}

/* INPUTS */

.stTextInput input,
.stTextArea textarea {
    background: #1c2036;
    color: white;
    border-radius: 10px;
}

/* AI CARDS */

.ai-card {
    padding: 22px;
    border: 1px solid #66578c;
    border-radius: 18px;
    background: linear-gradient(
        140deg,
        rgba(113, 77, 170, .20),
        rgba(30, 150, 157, .12)
    );
    min-height: 135px;
    transition: .3s;
}

.ai-card:hover {
    border-color: #a8e9ff;
    box-shadow: 0 0 20px #7455a955;
    transform: translateY(-3px);
}

.ai-card h3 {
    color: #e6d4ff;
    font-size: 21px;
}

.ai-card p {
    color: #c7c5df;
}

/* FOOTER */

.footer {
    border-top: 1px solid #4a416c;
    margin-top: 35px;
    padding: 25px;
    text-align: center;
    color: #c5b8df;
}

.footer strong {
    color: #e2c6ff;
    font-size: 19px;
    font-weight: 950;
    letter-spacing: 1.5px;
    text-shadow: 0 0 12px #9c70dc;
}

</style>
"""

st.markdown(CSS, unsafe_allow_html=True)


# ============================================
# 3. MAGICAL HERO SECTION
# ============================================

hero_html = """
<div class="hero">
    <details>
        <summary class="magic-trigger">

            <div class="hero-title">
                ✦ AI INTERVIEW ASSISTANT ✦
            </div>

            <div class="creator">
                CREATED BY MUNEERA BEGAM
            </div>

            <div class="tagline">
                Prepare Smart • Practice Better • Shine Brighter
            </div>

            <div class="magic-hint">
                ✨ Tap the title to release the magic ✨
            </div>

        </summary>

        <div class="magic-stage">
            <span>🦋</span>
            <span>🦋</span>
            <span>🦋</span>
            <span>🦋</span>
            <span>🦋</span>
        </div>
    </details>
</div>
"""

st.markdown(
    textwrap.dedent(hero_html),
    unsafe_allow_html=True
)


# ============================================
# 4. SIDEBAR - PROFILE
# ============================================

st.sidebar.markdown("# 🦋 AURORA STUDIO")
st.sidebar.caption("YOUR PERSONAL AI INTERVIEW WORLD")
st.sidebar.markdown("---")

with st.sidebar.expander("🪞 YOUR PROFILE", expanded=True):

    name = st.text_input(
        "Your Name",
        placeholder="Enter your name"
    )

    year = st.selectbox(
        "Academic Year",
        [
            "1st Year",
            "2nd Year",
            "3rd Year",
            "4th Year"
        ]
    )

    college = st.text_input(
        "College Name",
        placeholder="Enter college name"
    )

    introduction = st.text_area(
        "Self Introduction",
        placeholder="Tell us about yourself..."
    )


# ============================================
# 5. SIDEBAR - PROJECT DETAILS
# ============================================

with st.sidebar.expander("🧬 PROJECT LAB", expanded=False):

    project_title = st.text_input(
        "Project Title",
        placeholder="Enter your project title"
    )

    project_description = st.text_area(
        "Project Description",
        placeholder="Explain your project and technologies..."
    )


# ============================================
# 6. AI MODEL SELECTION
# ============================================

st.sidebar.markdown("---")
st.sidebar.markdown("### 🧠 CHOOSE YOUR AI ENGINE")

model_choice = st.sidebar.radio(
    "Select AI Model",
    [
        "🫧 Google Gemini",
        "🪐 Qwen3 32B"
    ]
)

st.sidebar.markdown("---")
st.sidebar.success("✦ YOUR AI STUDIO IS READY ✦")


# ============================================
# 7. JOB ROLE AND DIFFICULTY
# ============================================

st.markdown(
    '<div class="section-heading">💼 CHOOSE YOUR CAREER PATH</div>',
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
        [
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    )


# ============================================
# 8. AI MODEL SHOWCASE
# ============================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">✧ MEET YOUR AI ENGINES</div>',
    unsafe_allow_html=True
)

ai1, ai2 = st.columns(2)

with ai1:

    st.markdown("""
    <div class="ai-card">
        <h3>🫧 GEMINI</h3>
        <p>Google AI-powered interview preparation.</p>
        <small>Gemini 2.5 Flash-Lite</small>
    </div>
    """, unsafe_allow_html=True)

with ai2:

    st.markdown("""
    <div class="ai-card">
        <h3>🪐 QWEN</h3>
        <p>Technical reasoning and coding practice.</p>
        <small>Qwen3 32B</small>
    </div>
    """, unsafe_allow_html=True)


# ============================================
# 9. AI GENERATION FUNCTION
# ============================================

def generate_response(prompt, selected_model):

    system_instruction = """
    You are an expert technical interviewer.

    Generate exactly five technical interview questions
    with clear and accurate answers.

    Follow the candidate's job role and selected difficulty.
    Use project details where provided.
    Include practical and real-world interview questions.

    Do not generate more or fewer than five questions.
    Format each question and answer clearly.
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
            model="gemini-2.5-flash-lite",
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


# ============================================
# 10. GENERATE INTERVIEW
# ============================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">🪄 CREATE YOUR PERSONAL INTERVIEW</div>',
    unsafe_allow_html=True
)

if st.button(
    "✨ GENERATE MY INTERVIEW ✨",
    use_container_width=True
):

    if not name.strip():

        st.warning("🪞 Please enter your name in Your Profile.")

    elif not introduction.strip():

        st.warning("✍️ Please enter your self introduction.")

    else:

        prompt = f"""
        Generate exactly 5 technical interview questions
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

        INSTRUCTIONS:

        1. Generate exactly 5 questions with answers.
        2. Match the selected job role.
        3. Match the selected difficulty level.
        4. Consider the candidate's academic background.
        5. Include project-based questions if details exist.
        6. Include practical real-world questions.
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
                "🦋 Magic is happening... Your interview is being created!"
            ):

                output = generate_response(
                    prompt,
                    model_choice
                )

            st.success("✨ YOUR INTERVIEW IS READY! ✨")

            st.balloons()

            st.markdown("---")

            st.markdown(
                '<div class="section-heading">💎 YOUR INTERVIEW COLLECTION</div>',
                unsafe_allow_html=True
            )

            with st.container(border=True):

                st.markdown(output)

            st.download_button(
                label="🧾 DOWNLOAD MY INTERVIEW",
                data=output,
                file_name="AI_Interview_Assistant.txt",
                mime="text/plain",
                use_container_width=True
            )

        except Exception as e:

            st.error(
                f"⚠️ Interview generation failed: {str(e)}"
            )


# ============================================
# 11. FOOTER
# ============================================

st.markdown("""
<div class="footer">

    ✧ EVERY GREAT CAREER BEGINS WITH PREPARATION ✧

    <br><br>

    <strong>CREATED BY MUNEERA BEGAM</strong>

    <br><br>

    🦋 AI INTERVIEW ASSISTANT 🦋

</div>
""", unsafe_allow_html=True)
