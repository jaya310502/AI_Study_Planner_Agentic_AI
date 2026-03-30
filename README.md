# 📚 Agentic AI Study Planner

An intelligent, multi-agent study planning system that leverages Large Language Models (LLMs) to create personalized, structured, and efficient study schedules. Built with **Streamlit**, **LangChain**, and **Groq**.

## 🌟 Features

- **Smart Topic Decomposition**: Automatically breaks down any complex subject into a logical sequence of subtopics (from basics to advanced).
- **Day-Wise Scheduling**: Generates a detailed study plan based on your available days and daily hour commitment.
- **Multi-Agent Architecture**: Uses specialized agents for planning, scheduling, progress tracking, and reflection.
- **Interactive UI**: Clean and intuitive interface powered by Streamlit.

## 🤖 AI Agents

The system utilizes four distinct agents to provide a comprehensive study experience:

1.  **Planner Agent**: Analyzes the main topic and generates an ordered list of subtopics.
2.  **Scheduler Agent**: Takes the subtopics and user constraints (days/hours) to build a day-by-day task list.
3.  **Progress Agent**: Acts as a motivational coach, providing feedback and encouragement based on completed days.
4.  **Reflection Agent**: Analyzes your learning experience and suggests productivity improvements or plan adjustments.

## 🛠️ Tech Stack

- **Frontend**: [Streamlit](https://streamlit.io/)
- **Orchestration**: [LangChain](https://www.langchain.com/)
- **LLM Provider**: [Groq](https://groq.com/) (using Llama models)
- **Language**: Python 3.x

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- A Groq API Key (Get one at [console.groq.com](https://console.groq.com/))

### Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/jaya310502/AI_Study_Planner_Agentic_AI.git
    cd AI_Study_Planner_Agentic_AI
    ```

2.  **Create a virtual environment**:
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up environment variables**:
    Create a `.env` file in the root directory and add your Groq API key:
    ```env
    GROQ_API_KEY=your_groq_api_key_here
    ```

### Running the App

```bash
streamlit run app.py
```

## 📂 Project Structure

```text
├── agents/
│   ├── planner_agent.py      # Logic for breaking down topics
│   ├── scheduler_agent.py    # Logic for day-wise scheduling
│   ├── progress_agent.py     # Motivational feedback logic
│   └── reflection_agent.py   # Learning analysis logic
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
└── .env                      # Environment variables (API Keys)
```

## 🤝 Contributing

Contributions are welcome! Feel free to open issues or submit pull requests to improve the agents or the UI.

## 📄 License

[MIT License](LICENSE)
