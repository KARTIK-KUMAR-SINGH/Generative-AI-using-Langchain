from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence , RunnableParallel

load_dotenv()

model = ChatGroq(
    model = 'openai/gpt-oss-120b' ,
    temperature = 0.5
)

prompt1 = PromptTemplate(
    template = 'Generate a post specialised of twitter on the {topic}' ,
    input_variables = ['topic']
)

prompt2 = PromptTemplate(
    template = 'Generate a post specialised for linkedin on the {topic}' , 
    input_variables = ['topic']
)

parser = StrOutputParser()

parallel_chain = RunnableParallel({
    'tweet' : RunnableSequence(prompt1 , model , parser) ,
    'linked_in' : RunnableSequence(prompt2 , model , parser)
})

result = parallel_chain.invoke({'topic' : 'AI'})

print(result['tweet'])
print(result['linked_in'])