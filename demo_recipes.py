import os
import json
from dotenv import load_dotenv
from atlas_mem import Brain

# Load API key from .env file
load_dotenv()

def print_result(title, result):
    print(f"\n--- {title} ---")
    print(json.dumps(result, indent=2) if isinstance(result, dict) else result)

def main():
    print("Initializing Atlas Brain...")
    
    # Initialize the official SDK client
    brain = Brain(
        api_key=os.getenv("ATLAS_API_KEY"),
        base_url="https://api.bsyncs.com" 
    )
    
    # ---------------------------------------------------------
    # Recipe 1: Standard Episodic Ingestion & Retrieval
    # ---------------------------------------------------------
    print("\n[1/3] Ingesting basic user facts...")
    
    # .add() automatically chunks, extracts entities, and stores vectors
    brain.add("User is a VP of Engineering. Prefers Python over Node.js.")
    
    # .search() runs hybrid retrieval across all layers automatically
    basic_context = brain.search("What is the user's role and language preference?")
    print_result("Basic Retrieval Context", basic_context)

    # ---------------------------------------------------------
    # Recipe 2: Multi-Hop Semantic Graph Reasoning
    # ---------------------------------------------------------
    print("\n[2/3] Ingesting fragmented enterprise data for multi-hop reasoning...")
    
    facts = [
        "Sarah Jenkins is the CTO of Acme Corp.",
        "Acme Corp just acquired SentinelX.",
        "David Chen is the lead security architect at SentinelX."
    ]
    for fact in facts:
        brain.add(fact)
    
    # Because Atlas extracts a semantic graph under the hood, it connects the dots
    graph_context = brain.search("Who is the ultimate technical executive overseeing David Chen?")
    print_result("Multi-Hop Graph Insight", graph_context)

    # ---------------------------------------------------------
    # Recipe 3: Context Resolution
    # ---------------------------------------------------------
    print("\n[3/3] Storing and searching technical resolutions...")
    
    brain.add("Resolution for Error Code X-900: The OAuth token is stale. Clear cache.")
    
    solution_context = brain.search("A user is seeing Error Code X-900, how do I fix it?")
    print_result("Error Resolution", solution_context)

if __name__ == "__main__":
    main()