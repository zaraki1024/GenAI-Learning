from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()
parser = JsonOutputParser()

#prompt1
prompt = PromptTemplate(template="Provide name, birthplace and date of birth of last 3 Indian prime ministers,\n {format_instructions}",
                        input_variables=[],
                        partial_variables={"format_instructions":parser.get_format_instructions()})


chain = prompt | model | parser

result = chain.invoke({})

print(result)