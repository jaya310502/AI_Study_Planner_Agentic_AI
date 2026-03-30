from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
import os


def reflection_agent(experience):
    llm = ChatGroq(
        model="llama3-8b-8192",
        temperature=0.5,
        api_key=os.getenv("GROQ_API_KEY"),
    )

    prompt = PromptTemplate(
        input_variables=["experience"],
        template="""
You are a learning reflection agent.

Student reflection:
{experience}

Analyze and provide:
- What went well
- What needs improvement
- Adjustments to the study plan
- Productivity tips
"""
    )

    chain = LLMChain(llm=llm, prompt=prompt)
    return chain.run(experience=experience)
