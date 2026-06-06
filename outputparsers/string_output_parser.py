from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()
parser = StrOutputParser()

#prompt1
prompt1 = PromptTemplate(template="Provide a short essay on {topic}", input_variables=["topic"])
#prompt2
prompt2 = PromptTemplate(template="Provide a 2 line summary for following {text}", input_variables=["text"])


chain = prompt1 | model | parser | prompt2 | model | parser

result = chain.invoke({"topic":"Agentic AI"})

print(result)