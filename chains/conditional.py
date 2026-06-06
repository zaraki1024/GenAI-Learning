from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda, RunnableBranch
from pydantic import BaseModel, Field
from typing import Literal
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

#class
class Feedback(BaseModel):
    sentiment_value: Literal["positive","negative"] = Field(description="sentiment type of the review")

parser1 = PydanticOutputParser(pydantic_object=Feedback)

classify_prompt = PromptTemplate(template="Classify the feedback sentiment into posotive or negative\n {feedback} \n {format_instruction}"
                         , input_variables=["feedback"]
                         ,partial_variables={'format_instruction':parser1.get_format_instructions()})

positive_prompt = PromptTemplate(template="Generate an appropriate message for this positive feedback\n {feedback}"
                         ,input_variables=["feedback"])

negative_prompt = PromptTemplate(template="Generate an appropriate message for this negative feedback\n {feedback}"
                         ,input_variables=["feedback"])

parser2 = StrOutputParser()

classifier_flow = classify_prompt | model | parser1

#result = classifier_flow.invoke({"feedback":"i like it"})

branch_flow = RunnableBranch(
    (lambda x:x.sentiment_value == "positive", positive_prompt | model | parser2)
    ,(lambda x:x.sentiment_value == "negative", negative_prompt | model | parser2)
    ,RunnableLambda(lambda x: print("no valid sentiment found"))
)


chain = classifier_flow | branch_flow
result = chain.invoke({"feedback":"The smatphone suits my requirements"});
print(result)