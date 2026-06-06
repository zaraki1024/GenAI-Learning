from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model='gpt-4.1',temperature=0.5, max_completion_tokens=20)

result = model.invoke("write a 4 line poem on apple")

print(result)