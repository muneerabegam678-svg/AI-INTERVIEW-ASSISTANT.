import streamlit as st
from groq import Groq

st.set_page_config ( page_title = "ai_interview_assist" )

st.title( "AI INTERVIEW ASSISTANT")

st.caption (" Created by MUNEERA BEGAM")

role = st.selectbox ("Job Role",["python developer", "java developer","data analyst","full stack developer"])

key = st.secrets["GROQ_API_KEY"]
client = Groq(api_key = key)
prompt = "Generate 5 interview questions for the role of" + role

if st.button("Generate response"):
  response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
          "role": "system",
          "content" : "you are a 10 years experience technical interviewer"
        },
         {
           "role" : "user",
           "content": prompt }],
    
     temperature=0.7,
     max_tokens=1000
)

    output = response.choice[0].message.content
    st.write(output)


