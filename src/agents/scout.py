import os
from langchain_community.tools.tavily_search import TavilySearchResults

def search_jobs(state):
    """
    Node: The Scout
    Function: Searches for recent job postings if no JD is provided.
    """
    print("\n--- SCOUTING FOR JOBS ---")
    
    # If the user already pasted a JD in the input, skip searching
    if state.get("job_description"):
        print("Job Description provided by user. Skipping search.")
        return {"job_description": state["job_description"]}
    
    # Otherwise, search the web
    query = state.get("search_query", "Junior Data Scientist jobs in India")
    
    # Initialize Tavily Tool
    tool = TavilySearchResults(
        max_results=1,
        include_answer=True,
        include_raw_content=True,
        api_key=os.getenv("TAVILY_API_KEY")
    )
    
    # Perform Search
    results = tool.invoke({"query": query})
    
    # In a real app, you would loop through results. 
    # For this demo, we just take the first result's content.
    first_job_content = results[0]['content']
    
    print(f"Found job data: {results[0]['url']}")
    
    return {"job_description": first_job_content, "job_url": results[0]['url']}