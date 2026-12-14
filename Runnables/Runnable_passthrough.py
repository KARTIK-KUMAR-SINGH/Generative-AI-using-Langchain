from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence , RunnableParallel , RunnablePassthrough

load_dotenv()

model = ChatGroq(
    model = 'openai/gpt-oss-120b' ,
    temperature = 0.5
)

prompt1 = PromptTemplate(
    template = 'tell me a joke on the {topic}' ,
    input_variables = ['topic']
)

prompt2 = PromptTemplate(
    template = 'Explain me the joke \n {text}',
    input_variables = ['text']
)

parser = StrOutputParser()

joke_gen_chain = RunnableSequence(prompt1 , model , parser)

parallel_chain = RunnableParallel({
    'joke' : RunnablePassthrough() ,
    'explanation' : RunnableSequence(prompt2 , model , parser)
})

final_chain = RunnableSequence(joke_gen_chain , parallel_chain)

print(final_chain.invoke({'topic' : 'cricket'}))