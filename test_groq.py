from dotenv import load_dotenv
from groq import Groq

load_dotenv()      # loads GROQ_API_KEY from your .env file
client = Groq()    # reads the key automatically

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content": "Explain recursion simply"}],
)
print(response.choices[0].message.content)