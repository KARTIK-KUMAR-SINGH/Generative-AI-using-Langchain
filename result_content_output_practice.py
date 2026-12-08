from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

load_dotenv()

model = ChatGroq(
    model = 'openai/gpt-oss-120b' , 
    temperature = 0.5
)

template1 = PromptTemplate(
    template = 'what is {topic}',
    input_variables = ['topic']
)

template2 = PromptTemplate(
    template = 'write a 2 line summary on {text}' ,
    input_variables = ['text']
)

prompt1 = template1.invoke({'topic' : 'deep leanring'})

result = model.invoke(prompt1)

prompt2 = template2.invoke({'text' : result.content})

result1 = model.invoke(prompt2)

print(result1.content)