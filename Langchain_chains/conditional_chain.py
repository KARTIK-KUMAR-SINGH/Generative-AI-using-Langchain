from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel , RunnableBranch , RunnableLambda
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel , Field
from typing import Literal

load_dotenv()

model = ChatGroq(
    model = 'openai/gpt-oss-120b' ,
    temperature = 0.5
)
parser = StrOutputParser()

class Feedback(BaseModel) :
    sentiment : Literal['positive' , 'negative'] = Field(description = 'Give the sentiment of the feedback')

parser2 = PydanticOutputParser(pydantic_object = Feedback)

prompt1 = PromptTemplate(
    template = 'Classify the sentiment as positive or negative \n {feedback} \n {format_instruction}' ,
    input_variables = ['feedback'],
    partial_variables = {'format_instruction' : parser2.get_format_instructions()}
)

classifier_chain = prompt1 | model | parser2

prompt2 = PromptTemplate(
    template = 'Write a appropriate response to this possitive feedback \n {feedback}' ,
    input_variables = ['feedback']
)

prompt3 = PromptTemplate(
    template = 'Write a appropriate response to this negative feedback \n {feedback}' ,
    input_variables = ['feedback']
)

branch_chain = RunnableBranch (
    (lambda x:x.sentiment == 'positive' , prompt2 | model | parser),
    (lambda x:x.sentiment == 'negative' , prompt3 | model | parser) ,
    RunnableLambda(lambda x: "could not find sentiment")
)

chain = classifier_chain | branch_chain

print(chain.invoke({'feedback' : 'The mobile phone is not really good'}))

chain.get_graph().print_ascii()