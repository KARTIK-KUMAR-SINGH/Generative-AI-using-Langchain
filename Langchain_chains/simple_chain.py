from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatGroq(
    model = 'openai/gpt-oss-120b' ,
    temperature = 0.5
)

prompt = PromptTemplate(
    template = "Generate 5 instresting facts about {topic}" ,
    input_variables = ['topic']
)

parser = StrOutputParser()

chain = prompt | model | parser 

result = chain.invoke({'topic' : 'deep learning'})

print(result)

chain.get_graph().print_ascii()