from dotenv import load_dotenv
import os

from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    raise ValueError("GROQ_API_KEY not found")

scheduler_prompt = ChatPromptTemplate.from_template(
    """
    You are a smart study scheduler.

    Topic: {topic}
    Subtopics:
    {subtopics}

    Total days: {days}
    Hours per day: {hours}

    Create a DAY-WISE study schedule.

    Rules:
    - Distribute subtopics evenly
    - Allocate hours per day properly
    - Include revision/practice when possible

    Output format:
    Day 1:
      Topics:
      Hours:
      Tasks:

    Day 2:
    ...
    """
)

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)

scheduler_agent = scheduler_prompt | llm | StrOutputParser()
