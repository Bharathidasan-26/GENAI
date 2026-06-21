import os
import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

#ENV setup
load_dotenv()
api_key=os.getenv('GOOGLE_API_KEY')

if not api_key:
    st.error('Google api key not found please chech your .env file')
    
#Gemini LLm model

llm=ChatGoogleGenerativeAI(
    model='gemini-2.5-flash',
    temperature=0.7,
    google_api_key=api_key
)

#-------------
# Streamlit UI
#-------------

st.set_page_config(page_title="Prompt Engineering Lab",layout="wide")
st.title("AI Powered Application")
st.caption("Build powerful prompts using Role + Task + constraints + Examples + Format ")

#------------------
# Options
#------------------

roles = [
    "Senior Software Engineer",
    "Data Science Trainer",
    "Gen-Z Content Creator",
    "Socratic Teacher",
    "Startup Founder",
    "Stand-up Comedian",
    "Strict Code Reviewer",
    "AI Interviewer",
    "Bollywood Script Writer",
    "My brutally honest mentor"
]

tasks = [
    "Explain",
    "Rewrite",
    "Summarize",
    "Teach step-by-step",
    "Critically analyze",
    "Create interview questions on",
    "Simplify for beginners",
    "Convert into a story",
    "Make it funny",
    "Give real-world applications of"
]

constraints = [
    "Use simple English",
    "Avoid technical jargon",
    "Under 100 words",
    "Use bullet points",
    "Use emojis",
    "No emojis",
    "Explain like I am 10",
    "Add Indian context",
    "Be concise",
    "Be dramatic"
]

examples = [
    "No examples",
    "Provide 1 example",
    "Provide 2 real-world examples",
    "Provide analogy-based example",
    "Provide code example"
]

formats = [
    "Plain paragraph",
    "Bullet points",
    "Numbered steps",
    "Markdown table",
    "Q&A format",
    "Cheat-sheet style",
    "Interview-ready answer"
] 

col1,col2=st.columns(2)

with col1:
    role=st.selectbox("Role",roles)
    task=st.selectbox("Task",tasks)
    example_mode=st.selectbox("Examples",examples)

with col2:
    output_format=st.selectbox("Output Fortmat",formats)
    selected_constraints=st.multiselect("Constraints",constraints)
    
content=st.text_area(
    "Content / Topic",
    placeholder="Enter your topic or task here...",
    height=160
)

#----------------
# promtp template
#-------------

prompt=PromptTemplate.from_template(
"""
Role:
You are acting as{role}.

TASK:
Your Task is to {task} the following content.

Content:
{text}

constraints:
{constraints}

Examples:
{examples}

Output Format:
{format}

Rules:
- Follow all constraints strictly
-Do not mention prompt structure
-Be clear,accurate and engaging

Final Answer:
"""
)

# compiletion anchor Final answer

constraints_text=(
    "-" + "\n- ".join(selected_constraints)
    if selected_constraints else "No specific constraints"
)


#---------------
#Button---------
#---------------
if st.button('Gernerate'):
    if not content.strip():
        st.warning("Please enter some content")
    else:
        with st.spinner('AI is thinking'):
            try:
                response=llm.invoke(
                    prompt.format(
                        role=role,
                        task=task,
                        text=content,
                        constraints=constraints_text,
                        examples=example_mode,
                        format=output_format
                    )
                )
        
                st.markdown("AI output")
                st.write(response.content)
            except Exception as e:
                st.error(f"Error:{e}")

#----------------

#Footer

#----------------

st.markdown('----')

st.caption('Built by Bharathidasan with the Guidance by Suchana mam using Langchain + Gemini 2.5-flash')
                



