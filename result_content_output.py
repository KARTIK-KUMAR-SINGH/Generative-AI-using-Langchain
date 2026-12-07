from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate , load_prompt
import streamlit as st


load_dotenv()

model = ChatGroq(
    model = "openai/gpt-oss-120b",
    temperature = 0.5 ,
)

#1st prompt ----> detailed report
template1 = PromptTemplate(
    template = 'write a detailed report on {topic}',
    input_variables = ['topic']
)

template2 = PromptTemplate(
    template = 'write a 5 line summary on the following text /n{text}' ,
    input_variables = ['text']
)

prompt1 = template1.invoke({'topic' : 'deep leanring'})

result = model.invoke(prompt1)

prompt2 = template2.invoke({'text' : result.content})

result1 = model.invoke(prompt2)

print(result1.content)