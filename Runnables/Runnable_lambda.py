from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence , RunnablePassthrough , RunnableParallel , RunnableLambda

load_dotenv()

def word_count(text) :
    return len(text.split())

model = ChatGroq(
    model = 'openai/gpt-oss-120b' , 
    temperature = 0.5
)

prompt = PromptTemplate(
    template = 'write a joke on the {topic}' ,
    input_variables = ['topic']
)

parser = StrOutputParser()

joke_gen_chain = RunnableSequence(prompt , model , parser)

parallel_chain = RunnableParallel({
    'joke' : RunnablePassthrough() ,
    'word_count' : RunnableLambda(word_count)
})

final_chain = RunnableSequence(joke_gen_chain , parallel_chain)

result = final_chain.invoke({'topic' : 'AI'})

final_result = """{} \n word count - {}""".format(result['joke'] , result['word_count'])

print(final_result)