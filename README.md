# 🤖 Autonomous Resume Tailoring Agent

An Agentic AI workflow that autonomously finds jobs and rewrites resumes to match specific Job Descriptions (JD).

## 🧠 Architecture
Built using **LangGraph** to manage a cyclical state between three agents:
1.  **Scout Node:** Searches job boards (or accepts direct JD input).
2.  **Tailor Node (Writer):** Uses Llama-3-70b to rewrite the resume summary and skills using RAG (Retrieval Augmented Generation).
3.  **Critic Node (Evaluator):** Acts as a hiring manager. It scores the resume (0-100). If the score is < 80, it sends feedback back to the Tailor for a rewrite loop.

## 🛠️ Tech Stack
* **Orchestration:** LangGraph (StateGraph)
* **LLM:** Llama-3.3-70b-versatile (via Groq API)
* **Tools:** Tavily Search API, WeasyPrint (HTML/PDF generation)

## 🚀 How to Run
1.  Clone the repo:
    ```bash
    git clone [https://github.com/YOUR_USERNAME/autonomous-resume-agent.git](https://github.com/YOUR_USERNAME/autonomous-resume-agent.git)
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Set up `.env` with `GROQ_API_KEY` and `TAVILY_API_KEY`.
4.  Run the agent:
    ```bash
    python main.py
    ```
