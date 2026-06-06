from langchain_core.prompts import PromptTemplate

# template
template = PromptTemplate(
    template="""
Please summarize the term insurance policy titled "{policy_input}" with the following specifications:
Explanation Style: {style_input}  
Explanation Length: {length_input}  
1. Statistical Details:  
   - Include all figures like claim settlement ratios etc.  
2. Analogies:  
   - Use relatable analogies to simplify premium calculations
If certain information is not available in the paper, respond with: "Insufficient information available" instead of guessing.  
Ensure the summary is clear, accurate, and aligned with the provided style and length.
""",
input_variables=['policy_input', 'style_input','length_input'],
validate_template=True
)

template.save('template.json')