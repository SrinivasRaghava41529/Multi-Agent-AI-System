from src.graph import app
from langchain_core.messages import HumanMessage

def test_system():
    print("--- Starting Enterprise Agent Test ---\n")
    
    # We ask a specific question that should trigger the SQL Agent
    # based on the database we downloaded earlier.
    query = "What was our total bill revenue trend, and based on the documents, what is our Q3 strategy?"
    print(f"User Query: {query}\n")
    
    # Initialize the state clipboard
    initial_state = {
        "messages": [HumanMessage(content=query)],
        "next_node": "",
        "extracted_data": ""
    }
    
    # Invoke the graph with our starting state
    app.invoke(initial_state)

if __name__ == "__main__":
    test_system()