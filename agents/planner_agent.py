from dotenv import load_dotenv
import os

from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    raise ValueError("GROQ_API_KEY not found")

planner_prompt = ChatPromptTemplate.from_template(
    """
    You are an expert curriculum planner.

    Topic: {topic}

    Break this topic into a clear list of subtopics,
    ordered from basics to advanced.

    Output ONLY as a bullet list.
    """
)

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)

planner_agent = planner_prompt | llm | StrOutputParser()
