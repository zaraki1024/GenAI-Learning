from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, load_prompt
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

st.header('Insurance research tool')

policy_input = st.selectbox( "Select term insurance policy", ["Axis Max Life Smart Term Plan Plus", "HDFC Life Click 2 Protect Super", "Tata AIA Sampoorna Raksha Promise", "ICICI Prudential iProtect Smart"] )

style_input = st.selectbox( "Select Response Style", ["Beginner-Friendly", "Technical", "Statistics"] ) 

length_input = st.selectbox( "Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"] )


model = ChatOpenAI();
template = load_prompt("template.json");


if st.button('Summarize'):
    chain = template | model
    result = chain.invoke({
        'policy_input':policy_input,
        'style_input':style_input,
        'length_input':length_input
    })
    st.write(result.content)