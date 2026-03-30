import streamlit as st

from agents.planner_agent import planner_agent
from agents.scheduler_agent import scheduler_agent

st.set_page_config(page_title="Agentic AI Study Planner", layout="centered")

st.title("📚 Agentic AI Study Planner")
st.write("Enter your topic and available time to get a smart study schedule.")

# Inputs
topic = st.text_input("📌 Topic to prepare")

days = st.number_input(
    "📅 Number of days",
    min_value=1,
    max_value=365,
    step=1
)

hours = st.number_input(
    "⏱️ Hours per day",
    min_value=1,
    max_value=12,
    step=1
)

if st.button("Generate Schedule"):
    if not topic:
        st.warning("Please enter a topic.")
    else:
        with st.spinner("Planning your study schedule..."):
            # Step 1: Planner Agent
            subtopics = planner_agent.invoke({"topic": topic})

            # Step 2: Scheduler Agent
            schedule = scheduler_agent.invoke(
                {
                    "topic": topic,
                    "subtopics": subtopics,
                    "days": days,
                    "hours": hours
                }
            )

            st.subheader("🗓️ Study Schedule")
            st.markdown(schedule)
