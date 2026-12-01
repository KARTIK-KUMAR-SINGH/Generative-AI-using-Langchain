from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate , load_prompt
import streamlit as st

load_dotenv()

model = ChatGroq(
    model = "openai/gpt-oss-120b",
    temperature = 0.5,
    max_tokens = 1000,
)

st.header('Research Tool')
user_input = st.text_input('Enter your prompt')
if st.button('sumarize') :
    result = model.invoke(user_input)
    st.write(result.content)