
import streamlit as st
import time

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI INTERVIEW ASSISTANT",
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
    margin-top: 35px;
}
.creator {
    text-align: center;
    color: #999999;
    margin-bottom: 30px;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. SIDEBAR - USER PROFILE
# ==========================================

st.sidebar.title("AI INTERVIEW ASSISTANT")

with st.sidebar.expander("👤 Your Profile", expanded=False):

    name = st.text_input("Name", placeholder="Enter your name")

    year = st.selectbox(
        "Year",
        ["1st Year", "2nd Year", "3rd Year", "4th Year"]
    )

    college = st.text_input(
        "College",
        placeholder="Enter college name"
    )

    introduction = st.text_area(
        "Self Introduction",
        placeholder="Introduce yourself..."
    )

# ==========================================
# 4. PROJECT DESCRIPTION
# ==========================================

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
        placeholder="Explain your project..."
    )

# ==========================================
# 5. AI MODEL SELECTION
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

st.sidebar.caption("Demo mode - No API required")

# ==========================================
# 6. MAIN PAGE
# ==========================================

st.markdown(
    '<div class="main-title">AI INTERVIEW ASSISTANT 💛</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="creator">Created by MUNEERA BEGAM</div>',
    unsafe_allow_html=True
)

# ==========================================
# 7. JOB ROLE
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
# 8. DIFFICULTY LEVEL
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
# 9. DEMO QUESTION GENERATOR
# ==========================================

def generate_demo_response(role, difficulty,
                           project_title, project_description):

    role_lower = role.lower()

    if "python" in role_lower:

        questions = [
            (
                "What is Python?",
                "Python is a high-level, interpreted programming "
                "language known for its simple syntax."
            ),
            (
                "What are Python data types?",
                "Common data types include int, float, string, "
                "boolean, list, tuple, set and dictionary."
            ),
            (
                "What is a list in Python?",
                "A list is an ordered and mutable collection "
                "of elements. Example: numbers = [10, 20, 30]."
            ),
            (
                "What is a function?",
                "A function is a reusable block of code defined "
                "using the def keyword."
            ),
            (
                "What is OOP in Python?",
                "Object-oriented programming organizes code "
                "using classes and objects."
            )
        ]

    elif "java" in role_lower:

        questions = [
            ("What is Java?",
             "Java is an object-oriented programming language."),
            ("What is JVM?",
             "JVM stands for Java Virtual Machine. It executes "
             "Java bytecode."),
            ("What is inheritance?",
             "Inheritance allows one class to acquire properties "
             "and methods from another class."),
            ("What is polymorphism?",
             "Polymorphism allows one interface to have multiple "
             "implementations."),
            ("What is an interface?",
             "An interface defines a contract that implementing "
             "classes must follow.")
        ]

    elif "data analyst" in role_lower:

        questions = [
            ("What is Data Analysis?",
             "Data analysis is the process of inspecting and "
             "interpreting data to find useful information."),
            ("What is SQL?",
             "SQL is used to manage and retrieve data from "
             "relational databases."),
            ("What is data cleaning?",
             "Data cleaning identifies and handles missing, "
             "duplicate and incorrect values."),
            ("What is a dashboard?",
             "A dashboard presents important information using "
             "visualizations and key performance indicators."),
            ("What is correlation?",
             "Correlation measures the relationship between "
             "two variables.")
        ]

    elif "machine learning" in role_lower or "ai engineer" in role_lower:

        questions = [
            ("What is Artificial Intelligence?",
             "AI enables machines to perform tasks that normally "
             "require human intelligence."),
            ("What is Machine Learning?",
             "Machine Learning enables systems to learn patterns "
             "from data."),
            ("What is supervised learning?",
             "It trains a model using labelled training data."),
            ("What is overfitting?",
             "Overfitting occurs when a model learns training "
             "data too closely and performs poorly on new data."),
            ("What is a neural network?",
             "A neural network is a computational model inspired "
             "by interconnected neurons.")
        ]

    elif "data scientist" in role_lower:

        questions = [
            ("What is Data Science?",
             "Data Science combines statistics, programming and "
             "domain knowledge to extract insights from data."),
            ("What is NumPy?",
             "NumPy is a Python library for numerical computing."),
            ("What is Pandas?",
             "Pandas is a Python library for data manipulation "
             "and analysis."),
            ("What is a dataset?",
             "A dataset is a structured collection of related data."),
            ("What is feature engineering?",
             "Feature engineering creates or transforms input "
             "variables to improve model performance.")
        ]

    elif "full stack" in role_lower:

        questions = [
            ("What is Full Stack Development?",
             "It involves developing both frontend and backend "
             "parts of an application."),
            ("What is HTML?",
             "HTML structures the content of web pages."),
            ("What is CSS?",
             "CSS controls the design and appearance of web pages."),
            ("What is JavaScript?",
             "JavaScript adds interactive functionality to websites."),
            ("What is an API?",
             "An API allows different software applications "
             "to communicate.")
        ]

    else:

        questions = [
            ("What is software engineering?",
             "It is the systematic development and maintenance "
             "of software."),
            ("What is an algorithm?",
             "An algorithm is a step-by-step procedure to solve "
             "a problem."),
            ("What is a database?",
             "A database is an organized collection of data."),
            ("What is debugging?",
             "Debugging is the process of finding and fixing "
             "program errors."),
            ("What is testing?",
             "Testing checks whether software works as expected.")
        ]

    result = f"""
# 🎯 Interview Preparation Results

**Candidate:** {name}

**Job Role:** {role}

**Difficulty:** {difficulty}

**Selected Model:** {model_choice}

**Mode:** Local Demonstration

---

"""

    for i, (question, answer) in enumerate(questions, 1):

        result += f"""
### Question {i}: {question}

**Answer:** {answer}

"""

    if project_title.strip() or project_description.strip():

        result += f"""
---

### Project-Based Interview Question

**Project:** {project_title}

**Question:** Explain your project, its objectives,
technologies used and how it solves a real-world problem.

**Suggested Answer:** My project is {project_title}.
{project_description}

"""

    result += """
---

*These are sample demonstration questions.
No external AI service was contacted.*
"""

    return result


# ==========================================
# 10. GENERATE RESPONSE
# ==========================================

if st.button("Generate response"):

    if not name.strip():

        st.warning("Please enter your name in Your Profile.")

    elif not introduction.strip():

        st.warning(
            "Please enter your self introduction in Your Profile."
        )

    else:

        try:

            with st.spinner(
                "⏳ Preparing your interview questions..."
            ):

                time.sleep(2)

                output = generate_demo_response(
                    role,
                    difficulty,
                    project_title,
                    project_description
                )

            st.success("Demo response generated successfully!")

            st.subheader("🎯 Your Interview Questions")

            st.markdown(output)

            st.download_button(
                label="📥 Download Questions",
                data=output,
                file_name="interview_questions.txt",
                mime="text/plain"
            )

        except Exception as e:

            st.error(f"Error: {e}")

# ==========================================
# 11. FOOTER
# ==========================================

st.divider()

st.caption(
    "Developed by Muneera Begam | "
    "AI Interview Assistant | Demo Version"
)


   
