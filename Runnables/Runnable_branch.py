from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence , RunnableLambda , RunnablePassthrough , RunnableParallel , RunnableBranch

load_dotenv()

model = ChatGroq(
    model = 'openai/gpt-oss-120b' ,
    temperature = 0.5
)

prompt1 = PromptTemplate(
    template = 'Generate a report on the {topic}' ,
    input_variables = ['topic']
)

prompt2 = PromptTemplate(
    template = 'Sumarize the {text}' ,
    input_variables = ['text']
)

parser = StrOutputParser()

report_gen_chain = prompt1 | model | parser

branch_chain = RunnableBranch(
    (lambda x : len(x.split()) > 200 , prompt2 | model | parser) ,
    RunnablePassthrough()
)

final_chain = RunnableSequence(report_gen_chain , branch_chain)

print(final_chain.invoke({'topic' : 'Russia vs ukraine'}))
#completed