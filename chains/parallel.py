from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel
from dotenv import load_dotenv

load_dotenv()

model1 = ChatOpenAI()
model2 = ChatGoogleGenerativeAI(model='gemini-2.5-flash')

prompt1 = PromptTemplate(template="Generate a summary from following text\n {text}"
                         , input_variables=["text"])
prompt2 = PromptTemplate(template="Generate a small quiz from following text\n {text}"
                         ,input_variables=["text"])
prompt3 = PromptTemplate(template="Merge both summary and quiz in one document\n summary -> {summary}, quiz-> {quiz}"
                         ,input_variables=["summary","quiz"])
parser = StrOutputParser()

parallelflow = RunnableParallel({
    "summary" : prompt1 | model1 | parser,
    "quiz" : prompt1 | model2 | parser,
})

mergeflow = prompt3 | model1 | parser

document = """
The Java Collections Framework (JCF) is a unified architecture for storing and manipulating groups of objects. It provides developers with ready-made data structures and algorithms, reducing programming effort and increasing performance. [1, 2, 3, 4, 5]  
Core Components 
The framework is built on a hierarchy of interfaces and implementing classes: 

• List: An ordered collection that allows duplicate elements. Common implementations include  (backed by a resizable array) and  (backed by a doubly-linked list). 
• Set: A collection that cannot contain duplicate elements.  offers high performance using a hash table, while  guarantees that elements are stored in a sorted order. 
• Queue: A collection designed for holding elements prior to processing, typically in a First-In-First-Out (FIFO) manner.  sorts elements based on natural ordering or a custom comparator. 
• Map: While not inheriting from the core  interface, a Map maps unique keys to values.  provides fast lookups, whereas  maintains keys in a sorted order. [23, 24, 25, 26, 27]  

Key Benefits 

• Reusability: High-performance implementations of data structures eliminate the need to write custom code. 
• Interoperability: Standardized interfaces allow different libraries to pass collections seamlessly. 
• Flexibility: Programs can change underlying data structure implementations easily with minimal code modification. [28, 29, 30, 31, 32]  
"""

chain = parallelflow | mergeflow
result = chain.invoke({"text":document});
print(result)
chain.get_graph().print_ascii()