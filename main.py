
import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
import streamlit as st

load_dotenv()

llm_model = os.getenv("model")

llm = ChatOllama(model=llm_model)

# Stage 1: Blog Planning
planning_prompt = ChatPromptTemplate.from_template(
    """
    You are a professional blog strategist.

    Topic: {topic}
    Tone: {tone}

    Create a concise blog brief containing:
    - Search intent
    - Target audience
    - Relevant keywords
    - Key subtopics
    - Logical H2/H3 outline

    Make reasonable assumptions. Prioritize useful information.
    Do not write the complete blog.
    """
)


# Stage 2: Blog Drafting
draft_prompt = ChatPromptTemplate.from_template(
    """
    You are an experienced professional blog writer.

    Content brief:
    {blog_brief}

    Writing tone: {tone}

    Write a complete, informative, SEO-friendly blog.

    Include an engaging introduction, structured sections,
    useful explanations, relevant examples, and a meaningful conclusion.

    Write naturally. Avoid repetition, generic AI-style expressions,
    keyword stuffing, and unnecessary filler.

    Never fabricate facts.

    """
)


planning_chain = planning_prompt | llm | StrOutputParser()
draft_chain = draft_prompt | llm | StrOutputParser()

st.header('AI Blog Generator')
topic = st.text_input("Topic", placeholder = 'Enter the Topic of Blog')
tone = st.selectbox("Select Tone", ['Nartural', 'Debate'])

if st.button('Generate Blog'):
    with st.spinner("Gathering Detials"):
        plan = planning_chain.invoke({
            "tone" : tone,
            "topic" : topic
        })

    with st.spinner('Drafting Blog'):
        draft = draft_chain.invoke({
            "blog_brief": plan,
            "tone": tone
        })

    st.markdown(draft)
    with st.expander('Markdown file', expanded=True):
        st.code(draft)
