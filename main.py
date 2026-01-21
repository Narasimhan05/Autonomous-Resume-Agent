import os
from dotenv import load_dotenv

# 1. LOAD KEYS FIRST (Before importing agents)
load_dotenv()

from typing import TypedDict, List
from langgraph.graph import StateGraph, END

# 2. IMPORT AGENTS
# Ensure you have the folders: src/agents/ and src/tools/
from src.agents.tailor import tailor_resume
from src.agents.critic import critique_resume
from src.agents.scout import search_jobs
from src.tools.pdf_generator import save_as_pdf

# 3. Define the State (The Memory of the Agent)
class AgentState(TypedDict):
    search_query: str      # What job to look for
    job_description: str   # The content of the JD
    job_url: str           # Link to the job
    
    current_resume: str    # The content of your master MD file
    tailored_resume: str   # The result from the Tailor
    
    fit_score: int         # Score from Critic
    critique: str          # Feedback from Critic
    revision_count: int    # Safety breaker (max 3 loops)

# 4. Define the Graph
workflow = StateGraph(AgentState)

# Add Nodes
workflow.add_node("scout", search_jobs)
workflow.add_node("tailor", tailor_resume)
workflow.add_node("critic", critique_resume)

# Define Edges (The Logic)
workflow.set_entry_point("scout")
workflow.add_edge("scout", "tailor")
workflow.add_edge("tailor", "critic")

# 5. The Conditional Edge (The "Agentic Loop")
def decide_next_step(state):
    score = state.get("fit_score", 0)
    revisions = state.get("revision_count", 0)
    
    # Logic: If score is good (>80) OR we tried too many times (3), stop.
    if score >= 80 or revisions >= 3:
        print(f"Deciding: FINISH (Score: {score}, Revisions: {revisions})")
        return "end"
    else:
        print(f"Deciding: REVISE (Score: {score} is too low. Trying again...)")
        return "tailor"

workflow.add_conditional_edges(
    "critic",
    decide_next_step,
    {
        "tailor": "tailor",
        "end": END
    }
)

# 6. Compile
app = workflow.compile()

# 7. Execution Function
def run_agent():
    # Load Master Resume
    # ensure "data/master_resume.md" exists
    try:
        with open("data/master_resume.md", "r", encoding="utf-8") as f:
            master_resume_content = f.read()
    except FileNotFoundError:
        print("ERROR: Could not find 'data/master_resume.md'. Please create it.")
        return

    # Initial State
  # Initial State
    initial_state = {
        # Instead of searching, we give it a specific JD text or URL
        "search_query": "ignored", 
        
        # PASTE THE FULL JOB DESCRIPTION TEXT HERE (Triple quotes for multi-line)
        "job_description": """ 
            [PASTE THE ENTIRE TEXT OF A REAL JOB DESCRIPTION HERE]
        """,
        
        "current_resume": master_resume_content,
        "revision_count": 0
    }

    print("Starting Agent...")
    
    # Run the graph
    result = app.invoke(initial_state)
    
    print("\n\n========== FINAL RESULT ==========")
    print(f"Job URL: {result.get('job_url')}")
    print(f"Final Score: {result.get('fit_score')}")
    
    # Save the Markdown result
    with open("final_resume.md", "w", encoding="utf-8") as f:
        f.write(result['tailored_resume'])
    print("\nSaved markdown to 'final_resume.md'")
    
    # Save PDF
    print("Generating PDF...")
    # Note: We pass "final_resume" without .pdf because the tool adds it
    save_as_pdf(result['tailored_resume'], "final_resume")
    print("Done!")
    
if __name__ == "__main__":
    run_agent()