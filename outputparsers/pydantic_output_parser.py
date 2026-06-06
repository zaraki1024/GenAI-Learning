from typing import List

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_classic.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

#class
class Person(BaseModel):
    name: str = Field(description="name of the person")
    city: str = Field(description="city of the person")
    age: int = Field(description="age of the person", gt=18, lt=80)

class PersonList(BaseModel):
    actors: List[Person] = Field(description="A list of people with their basic info")


parser = PydanticOutputParser(pydantic_object=PersonList)

#prompt1
prompt = PromptTemplate(template="Give name, age and city of 5 {ethnicity} people,\n {format_instructions}",
                        input_variables=["ethnicity"],
                        partial_variables={"format_instructions":parser.get_format_instructions()})


chain = prompt | model | parser

result = chain.invoke({"ethnicity":"Asian"})

print(result)