from dotenv import load_dotenv
load_dotenv()

import os
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_core.output_parsers import JsonOutputParser

# Load the LLM
llm = ChatGroq(
    temperature=0, 
    model_name="llama-3.3-70b-versatile",  # UPDATED MODEL NAME
    api_key=os.getenv("GROQ_API_KEY")
)

def critique_resume(state):
    """
    Node: The Critic
    Function: Evaluates the resume against the JD. Returns a score and feedback.
    """
    print(f"\n--- CRITIQUING RESUME ---")
    
    # Unpack state
    job_description = state["job_description"]
    tailored_resume = state["tailored_resume"]
    
    # The Prompt: Act as a strict Hiring Manager
    prompt_text = """
    You are a strict Technical Recruiter.
    
    JOB DESCRIPTION:
    {jd}
    
    CANDIDATE RESUME:
    {resume}
    
    TASK:
    Evaluate the resume's match to the JD. 
    Provide a score (0-100) and specific feedback on what is missing or weak.
    
    OUTPUT FORMAT (JSON ONLY):
    {{
        "score": 85,
        "feedback": "The resume mentions Python but lacks specific mention of PyTorch which is in the JD."
    }}
    """
    
    prompt = ChatPromptTemplate.from_template(prompt_text)
    # JsonOutputParser ensures we get a usable Python dictionary back, not just text
    chain = prompt | llm | JsonOutputParser()
    
    # Execute
    evaluation = chain.invoke({
        "jd": job_description, 
        "resume": tailored_resume
    })
    
    # Update state with the score and feedback
    return {
        "fit_score": evaluation["score"], 
        "critique": evaluation["feedback"]
    }

# Test block
if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    
    dummy_state = {
        "job_description": "We need an AI Engineer with LangGraph experience.",
        "tailored_resume": "I am a python developer.",
    }
    
    print(critique_resume(dummy_state))