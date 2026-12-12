from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel , Field

load_dotenv()

model = ChatGroq(
    model = 'openai/gpt-oss-120b' ,
    temperature = 0.5
)

class Person(BaseModel) :
    name : str = Field(description = 'Name of the Person')
    age : str = Field(description = 'Age of the person')
    city : str = Field(description = 'Name of the city the person belongs to')

parser = PydanticOutputParser(pydantic_object = Person)

template = PromptTemplate(
    template = 'Generate name , age and city of a fictional {place} person \n {format_instruction}' ,
    input_variables = ['place'] ,
    partial_variables = {'format_instruction' :parser.get_format_instructions()}
)

chain = template | model | parser

final_result = chain.invoke({'place' : 'assam'})

print(final_result)