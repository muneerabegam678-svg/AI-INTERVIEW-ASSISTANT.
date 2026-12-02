import streamlit as st
from groq import Groq

st.set_page_config ( page_title = "ai_interview_assist" )

st.title( "AI INTERVIEW ASSISTANT")

st.caption (" Created by MUNEERA BEGAM")

role = st.selectbox ("Job Role",["python developer", "java developer","data analyst","full stack developer"])
