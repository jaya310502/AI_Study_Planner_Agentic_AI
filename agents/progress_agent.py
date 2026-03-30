from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
import os


def progress_agent(completed_days, total_days):
    llm = ChatGroq(
        model="llama3-8b-8192",
        temperature=0.6,
        api_key=os.getenv("GROQ_API_KEY"),
    )

    prompt = PromptTemplate(
        input_variables=["completed", "total"],
        template="""
You are a motivational coach.

Student progress:
Completed days: {completed}
Total days: {total}

Provide:
- Progress summary
- Motivation
- Practical advice to stay consistent
"""
    )

    chain = LLMChain(llm=llm, prompt=prompt)
    return chain.run(completed=completed_days, total=total_days)
