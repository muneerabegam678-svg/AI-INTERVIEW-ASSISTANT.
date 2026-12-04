
import streamlit as st
import streamlit.components.v1 as components
from openai import OpenAI
from google import genai

# ==================================================
# 1. PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="🦋",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# 2. WEBSITE DESIGN
# ==================================================

st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(ellipse at 5% 10%, #382052 0%, transparent 35%),
        radial-gradient(ellipse at 95% 90%, #123d4d 0%, transparent 40%),
        #0c1020;
    color: #ffffff;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1d1733, #101d2c);
    border-right: 1px solid #66518e;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.section-heading {
    color: #b8eee9;
    font-size: 21px;
    font-weight: 850;
    margin: 22px 0 14px;
}

.stButton > button {
    min-height: 53px;
    border-radius: 15px;
    border: 1px solid #a98bff;
    background: linear-gradient(100deg, #7548bd, #168e9e);
    color: white;
    font-size: 16px;
    font-weight: 850;
    transition: all .3s ease;
}

.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 25px #9d79f0;
    color: white;
    border-color: #b5fff5;
}

[data-testid="stExpander"] {
    border: 1px solid #665584;
    border-radius: 15px;
    background: rgba(255,255,255,.035);
}

.stTextInput input,
.stTextArea textarea {
    background-color: #1c2036;
    color: white;
    border-radius: 10px;
}

.ai-card {
    padding: 23px;
    min-height: 135px;
    border: 1px solid #66578c;
    border-radius: 18px;
    background: linear-gradient(
        140deg,
        rgba(113,77,170,.23),
        rgba(30,150,157,.13)
    );
    transition: .3s;
}

.ai-card:hover {
    transform: translateY(-4px);
    border-color: #a8e9ff;
    box-shadow: 0 0 22px #7455a955;
}

.ai-card h3 {
    color: #e6d4ff;
}

.ai-card p {
    color: #d0c9e4;
}

.footer {
    text-align: center;
    padding: 30px 10px;
    margin-top: 35px;
    border-top: 1px solid #51456f;
    color: #c5b8df;
}

.footer strong {
    color: #e2c6ff;
    font-size: 21px;
    font-weight: 950;
    letter-spacing: 1.5px;
    text-shadow: 0 0 15px #9c70dc;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. INTERACTIVE MAGICAL TITLE
# ==================================================

components.html("""
<!DOCTYPE html>
<html>
<head>
<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: transparent;
}

.hero {
    position: relative;
    height: 355px;
    overflow: hidden;
    border-radius: 25px;
    border: 1px solid #9873cb;
    background:
        radial-gradient(circle at 15% 20%, #49306d, transparent 55%),
        radial-gradient(circle at 85% 80%, #14505d, transparent 55%),
        linear-gradient(135deg, #17152c, #111c31);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    box-shadow: 0 0 35px rgba(140, 97, 187, .2);
}

.title {
    position: relative;
    z-index: 5;
    cursor: pointer;
    font-size: clamp(25px, 4vw, 43px);
    font-weight: 950;
    letter-spacing: 2px;
    padding: 12px;
    background: linear-gradient(
        90deg, #f0caff, #8ffff0, #ffc5e7, #f0caff
    );
    background-size: 250% auto;
    color: transparent;
    background-clip: text;
    -webkit-background-clip: text;
    animation: gradient 5s linear infinite;
    transition: transform .3s;
}

@keyframes gradient {
    to { background-position: 250% center; }
}

.title:hover {
    transform: scale(1.05);
    filter: drop-shadow(0 0 15px #d5a4ff);
}

.creator {
    position: relative;
    z-index: 5;
    color: #ffffff;
    font-size: 20px;
    font-weight: 950;
    letter-spacing: 2px;
    margin-top: 12px;
    text-shadow: 0 0 15px #ba85ff;
}

.tagline {
    position: relative;
    z-index: 5;
    color: #d4c8ee;
    font-size: 14px;
    margin-top: 16px;
}

.hint {
    position: relative;
    z-index: 5;
    color: #c5a9f0;
    font-size: 12px;
    margin-top: 23px;
}

.butterfly {
    position: absolute;
    left: 50%;
    top: 65%;
    font-size: 30px;
    pointer-events: none;
    opacity: 0;
    z-index: 3;
}

.hero.fly .butterfly {
    animation: fly 3.5s ease-out forwards;
}

@keyframes fly {
    0% {
        opacity: 0;
        transform: translate(0, 0) scale(.3) rotate(0deg);
    }
    15% { opacity: 1; }
    100% {
        opacity: 0;
        transform:
            translate(var(--x), var(--y))
            scale(1.5)
            rotate(var(--r));
    }
}

.sparkle {
    position: absolute;
    z-index: 2;
    color: #fff0b5;
    pointer-events: none;
    animation: sparkle 1.5s ease-out forwards;
}

@keyframes sparkle {
    0% {
        opacity: 0;
        transform: scale(.2);
    }
    50% {
        opacity: 1;
        transform: scale(1.6);
    }
    100% {
        opacity: 0;
        transform: scale(.2) translateY(-45px);
    }
}

</style>
</head>

<body>

<div class="hero" id="hero">

    <div class="title" id="title">
        ✦ AI INTERVIEW ASSISTANT ✦
    </div>

    <div class="creator">
        CREATED BY MUNEERA BEGAM
    </div>

    <div class="tagline">
        Prepare Smart • Practice Better • Shine Brighter
    </div>

    <div class="hint">
        ✨ CLICK THE TITLE TO RELEASE THE MAGIC ✨
    </div>

</div>

<script>
const hero = document.getElementById("hero");
const title = document.getElementById("title");

function releaseMagic() {

    hero.classList.remove("fly");

    hero.querySelectorAll(".butterfly, .sparkle")
        .forEach(item => item.remove());

    const butterflies = [
        "🦋", "🦋", "🦋", "🦋", "🦋",
        "🦋", "🦋", "🦋", "🦋", "🦋",
        "🦋", "🦋", "🦋", "🦋"
    ];

    butterflies.forEach((emoji, index) => {

        const butterfly = document.createElement("span");

        butterfly.className = "butterfly";
        butterfly.textContent = emoji;

        butterfly.style.setProperty(
            "--x", (Math.random() * 700 - 350) + "px"
        );

        butterfly.style.setProperty(
            "--y", (-100 - Math.random() * 250) + "px"
        );

        butterfly.style.setProperty(
            "--r", (Math.random() * 140 - 70) + "deg"
        );

        butterfly.style.animationDelay =
            (index * 0.10) + "s";

        hero.appendChild(butterfly);
    });

    for (let i = 0; i < 24; i++) {

        const sparkle = document.createElement("span");

        sparkle.className = "sparkle";
        sparkle.textContent = "✦";

        sparkle.style.left = Math.random() * 95 + "%";
        sparkle.style.top = Math.random() * 90 + "%";
        sparkle.style.animationDelay =
            (Math.random() * 0.7) + "s";

        hero.appendChild(sparkle);
    }

    void hero.offsetWidth;
    hero.classList.add("fly");
}

title.addEventListener("click", releaseMagic);

</script>

</body>
</html>
""", height=375, scrolling=False)


# ==================================================
# 4. SIDEBAR PROFILE
# ==================================================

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


# ==================================================
# 5. PROJECT DETAILS
# ==================================================

with st.sidebar.expander("🧬 PROJECT LAB", expanded=False):

    project_title = st.text_input(
        "Project Title",
        placeholder="Enter your project title"
    )

    project_description = st.text_area(
        "Project Description",
        placeholder="Describe your project and technologies..."
    )


# ==================================================
# 6. MODEL SELECTION
# ==================================================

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
st.sidebar.success("✦ AI STUDIO READY ✦")


# ==================================================
# 7. JOB ROLE AND DIFFICULTY
# ==================================================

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
        ["Beginner", "Intermediate", "Advanced"]
    )


# ==================================================
# 8. MODEL SHOWCASE
# ==================================================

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


# ==================================================
# 9. AI RESPONSE FUNCTION
# ==================================================

def generate_response(prompt, selected_model):

    system_instruction = """
    You are an expert technical interviewer.

    Generate exactly FIVE technical interview questions
    with clear, accurate and practical answers.

    Match the candidate's job role, academic background,
    project and selected difficulty.

    Include project-related questions when details are provided.
    Do not generate more or fewer than five questions.

    Use this format:

    Question 1:
    Answer:

    Continue until Question 5.
    """

    # GEMINI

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


# ==================================================
# 10. GENERATE INTERVIEW
# ==================================================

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
        Generate exactly FIVE technical interview questions
        with answers.

        CANDIDATE PROFILE:
        Name: {name}
        Academic Year: {year}
        College: {college}
        Self Introduction: {introduction}

        JOB ROLE:
        {job_role}

        DIFFICULTY:
        {difficulty}

        PROJECT TITLE:
        {project_title}

        PROJECT DESCRIPTION:
        {project_description}

        REQUIREMENTS:
        1. Exactly five questions and five answers.
        2. Match the selected job role.
        3. Match the selected difficulty: {difficulty}.
        4. Consider academic background.
        5. Include project-based questions if project details exist.
        6. Include real-world technical interview questions.
        7. Explain every answer clearly.
        8. Do not generate more or fewer than five questions.
        """

        try:

            with st.spinner(
                "🦋 Magic is happening... Creating your interview!"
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
            st.error(f"⚠️ Generation failed: {str(e)}")


# ==================================================
# 11. FOOTER
# ==================================================

st.markdown("""
<div class="footer">
    ✧ EVERY GREAT CAREER BEGINS WITH PREPARATION ✧
    <br><br>
    <strong>CREATED BY MUNEERA BEGAM</strong>
    <br><br>
    🦋 AI INTERVIEW ASSISTANT 🦋
</div>
""", unsafe_allow_html=True)
