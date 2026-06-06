from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

prompt1 = PromptTemplate(template="Generate a detailed report on {topic}"
                         , input_variables=["topic"])
prompt2 = PromptTemplate(template="summarize the following text into 5 bullet points\n{text}"
                         ,input_variables=["text"])

parser = StrOutputParser()

chain = prompt1 | model | parser | prompt2 | model | parser
result = chain.invoke({"topic":"covid-19"})
print(result)
chain.get_graph().print_ascii()