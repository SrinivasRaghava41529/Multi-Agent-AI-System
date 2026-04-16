from langchain_core.messages import SystemMessage, HumanMessage
from src.config import llm
from src.state import AgentState
from src.tools.db_tools import db_tools_list

# 1. Bind the tools to our LLM. 
# This tells the LLM: "You have permission to use these functions."
llm_with_tools = llm.bind_tools(db_tools_list)

def sql_agent_node(state: AgentState) -> AgentState:
    """
    Translates user questions into SQL, executes the query via tools, 
    and saves the raw data to the state.
    """
    print("[SQL Agent] Activating...")
    
    # Get the user's original message
    user_query = state["messages"][0].content 
    
    # Create a strict persona for this specific agent
    system_prompt = SystemMessage(content="""
    You are a Senior Data Analyst AI. Your job is to extract financial data.
    1. Read the user's query.
    2. Use the execute_sql_query tool to fetch the requested data.
    3. Do NOT invent data. If the tool fails, say you cannot retrieve the data.
    """)
    
    # Combine the prompt and the user's query
    messages_to_pass = [system_prompt, HumanMessage(content=user_query)]
    
    # Invoke the LLM. Because tools are bound, if it decides to call a tool, 
    # it will return an 'AIMessage' containing 'tool_calls'
    response = llm_with_tools.invoke(messages_to_pass)
    
    # Check if the LLM decided to use our tool
    extracted_data = ""
    if response.tool_calls:
        for tool_call in response.tool_calls:
            # We map the tool name the LLM requested to our actual Python function
            if tool_call["name"] == "execute_sql_query":
                # Execute the tool using the arguments the LLM generated
                tool_result = db_tools_list[0].invoke(tool_call["args"])
                extracted_data += f"DB_RESULT: {tool_result}\n"
    else:
        extracted_data = "No database query was needed or executed."
        
    print(f"[SQL Agent] Extracted Data: {extracted_data.strip()}")
    
    # Update our State clipboard. 
    # We save the data to 'extracted_data' for the Synthesis Agent to use later.
    return {
        "extracted_data": extracted_data,
        "next_node": "synthesis" # Pass the baton to the final reporting agent
    }