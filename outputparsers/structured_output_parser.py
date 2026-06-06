from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_classic.output_parsers import ResponseSchema, StructuredOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()
schema = [
    ResponseSchema(name="fact_1", description="Fact about the topic"),
    ResponseSchema(name="fact_2", description="Fact about the topic"),
    ResponseSchema(name="fact_3", description="Fact about the topic")
    ]
parser = StructuredOutputParser.from_response_schemas(schema)

#prompt1
prompt = PromptTemplate(template="Provide me 5 facts about {topic},\n {format_instructions}",
                        input_variables=["topic"],
                        partial_variables={"format_instructions":parser.get_format_instructions()})


chain = prompt | model | parser

result = chain.invoke({"topic":"Mammals"})

print(result)