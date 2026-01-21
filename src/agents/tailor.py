from dotenv import load_dotenv
load_dotenv()

import os
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser

# Load the LLM (The Brain)
llm = ChatGroq(
    temperature=0, 
    model_name="llama-3.3-70b-versatile",  # UPDATED MODEL NAME
    api_key=os.getenv("GROQ_API_KEY")
)

def tailor_resume(state):
    """
    Node: The Tailor
    Function: Rewrites the resume summary and skills to match the JD.
    """
    print(f"\n--- TAILORING RESUME (Revision {state.get('revision_count', 0)}) ---")
    
    # Unpack the state
    job_description = state["job_description"]
    current_resume = state["current_resume"]
    
    # The Prompt: This is where the magic happens
    # We instruct the AI to be a professional resume writer
    prompt_text = """
    You are a Senior Technical Resume Writer for Data Science & AI roles.
    
    JOB DESCRIPTION:
    {jd}
    
    CANDIDATE'S MASTER RESUME:
    {resume}
    
    TASK:
    Rewrite the 'Professional Summary' and 'Technical Skills' sections to target the JD.
    
    STRICT RULES:
    1. NO greetings ("Hi", "Hello"). Start directly with "Data Science Undergraduate..." or "Results-oriented Developer...".
    2. Use professional, third-person or implied first-person tone (e.g., "Developed..." instead of "I developed...").
    3. Quantify results where possible (e.g., "Improved accuracy by 20%").
    4. Return ONLY the markdown content.
    """
    
    prompt = ChatPromptTemplate.from_template(prompt_text)
    chain = prompt | llm | StrOutputParser()
    
    # Execute the chain
    new_resume = chain.invoke({
        "jd": job_description, 
        "resume": current_resume
    })
    
    # Return the updated state
    return {
        "tailored_resume": new_resume, 
        "revision_count": state.get("revision_count", 0) + 1
    }

# Test block (Runs only if you execute this file directly)
if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    
    # Mock data for testing
    dummy_state = {
        "job_description": "We need an AI Engineer with LangGraph and Python experience.",
        "current_resume": "I am a python developer with interest in AI.",
        "revision_count": 0
    }
    
    result = tailor_resume(dummy_state)
    print(result["tailored_resume"])