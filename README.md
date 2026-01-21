# 🤖 Agentic AI Reverse Recruiter

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic_Workflow-orange)
![Groq](https://img.shields.io/badge/LLM-Llama3-purple)

A fully autonomous **Agentic AI Workflow** that finds job postings, analyzes them, and iteratively rewrites your resume to match the specific requirements. Built with **LangGraph** to simulate a human-in-the-loop review process.

## 🚀 Key Features

* **Autonomous Scouting:** Scrapes job descriptions from provided URLs or searches via Tavily API.
* **Cyclic "Self-Correction" Loop:** It doesn't just write; it *improves*. A "Critic" agent evaluates the resume and sends it back for rewrites until it hits a quality score of 80/100.
* **RAG-based Tailoring:** Uses Retrieval Augmented Generation to map your actual skills to the job description keywords without hallucinating false experience.
* **Multi-Format Output:** Generates both a raw Markdown file and a professional HTML/PDF resume.

---

## 🧠 System Architecture

This project uses a **StateGraph** to manage the workflow between three specialized AI Agents:

1.  **🕵️ Scout Agent:** Responsible for gathering data. It either accepts a direct Job Description (text/URL) or searches the web for relevant open roles.
2.  **✍️ Tailor Agent (The Writer):** Takes the `Master Resume` and the `Job Description` to generate a targeted version. It focuses on keyword alignment and summary restructuring.
3.  **⚖️ Critic Agent (The Manager):** Acts as a strict hiring manager. It scores the tailored resume (0-100) based on relevance.
    * *If Score < 80:* Feedback is sent back to the **Tailor** for another revision.
    * *If Score >= 80:* The resume is approved and published.

---

## 🛠️ Tech Stack

* **Core Logic:** Python 3.12+
* **Orchestration:** LangGraph (LangChain)
* **LLM Inference:** Groq API (Llama-3.3-70b-versatile) for ultra-fast, low-latency performance.
* **Web Search:** Tavily Search API (optimized for AI agents).
* **Document Generation:** Markdown + WeasyPrint (HTML/PDF rendering).

---

## 📦 Installation & Setup

### 1. Clone the Repository
```bash
git clone [https://github.com/YOUR_USERNAME/autonomous-resume-agent.git](https://github.com/YOUR_USERNAME/autonomous-resume-agent.git)
cd autonomous-resume-agent
