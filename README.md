# LangGraph + LangSmith Agentic AI Project

## 📌 Project Overview

This project demonstrates an **Agentic AI workflow** built using **LangGraph** and **LangSmith**, integrated with **LLM APIs (Groq/OpenAI-compatible models)**. The system is designed to orchestrate multiple AI agents in a graph-based execution flow, enabling structured reasoning, tool usage, and traceable AI interactions.

The project focuses on **modular agent design, state management, and observability**, making it suitable for real-world AI applications such as chatbots, summarization systems, and decision-support agents.

---

## 🚀 Key Features

* 🔗 **LangGraph-based workflow** for agent orchestration
* 🧠 **LLM-powered reasoning** using Groq / compatible APIs
* 📊 **LangSmith integration** for tracing, debugging, and monitoring
* 🛠️ Modular and extensible agent design
* 🧪 Easy to test and debug agent flows

---

## 🏗️ Project Structure

```
langgraph-langsmith-project/
│
├── main_langgraph_langsmith.py   # Main entry point
├── agents/                       # Agent definitions
├── tools/                        # Custom tools used by agents
├── prompts/                      # Prompt templates
├── requirements.txt              # Python dependencies
├── .env                          # API keys and environment variables
└── README.md                     # Project documentation
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone <repository-url>
cd langgraph-langsmith-project
```

### 2️⃣ Create a Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate  # Linux/Mac
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root and add:

```env
GROQ_API_KEY=your_groq_api_key
LANGCHAIN_API_KEY=your_langsmith_api_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=LangGraph-Agent-Project
```

⚠️ Ensure your API keys are valid to avoid authentication errors.

---

## ▶️ Running the Project

```bash
python main_langgraph_langsmith.py
```

The agent graph will execute step-by-step, and all interactions can be viewed in **LangSmith** for debugging and analysis.

---

## 🧪 Example Use Cases

* Agent-based question answering system
* Resume or document summarization
* Multi-step reasoning and decision making
* Tool-augmented AI assistants

---

## 🛠️ Technologies Used

* **Python 3.10+**
* **LangGraph**
* **LangChain**
* **LangSmith**
* **Groq LLM API**
* **dotenv**

---

## ❗ Common Issues & Fixes

### 🔴 Invalid API Key Error

Ensure your `.env` file is loaded correctly and contains a valid API key.

### 🔴 Model Decommissioned Error

Update the model name to a currently supported Groq model as per official documentation.

---

## 📈 Future Enhancements

* Add Streamlit UI
* Support multiple LLM providers
* Persistent memory for agents
* Deployment using Docker

---

## 👩‍💻 Author

**Aishwarya Bakale**
AI/ML Enthusiast | Agentic AI Developer

---

## ⭐ Acknowledgements

* LangChain & LangGraph Documentation
* LangSmith Observability Platform
* Groq API

---

Feel free to ⭐ star this repository if you find it useful!
