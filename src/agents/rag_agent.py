from langchain_core.messages import SystemMessage, HumanMessage
from src.config import llm
from src.state import AgentState
from src.tools.doc_tools import doc_tools_list

# Bind the document search tool to our LLM
llm_with_doc_tools = llm.bind_tools(doc_tools_list)

def rag_agent_node(state: AgentState) -> AgentState:
    """
    Translates user questions into document search queries, executes the search, 
    and saves the raw text data to the state.
    """
    print("[RAG Agent] Activating...")
    
    user_query = state["messages"][0].content 
    
    # Strict persona for the unstructured data researcher
    system_prompt = SystemMessage(content="""
    You are a Senior Strategy Analyst AI. Your job is to extract textual information from company documents.
    1. Read the user's query.
    2. Use the search_company_documents tool to fetch the requested data.
    3. You must search using precise keywords based on the user's request.
    """)
    
    messages_to_pass = [system_prompt, HumanMessage(content=user_query)]
    
    response = llm_with_doc_tools.invoke(messages_to_pass)
    
    extracted_data = ""
    if response.tool_calls:
        for tool_call in response.tool_calls:
            if tool_call["name"] == "search_company_documents":
                tool_result = doc_tools_list[0].invoke(tool_call["args"])
                extracted_data += f"DOC_RESULT: \n{tool_result}\n"
    else:
        extracted_data = "No document search was needed or executed."
        
    print(f"[RAG Agent] Extracted Data:\n{extracted_data.strip()[:200]}... (truncated)")
    
    # Save the data and pass the baton to the Synthesis agent
    return {
        "extracted_data": extracted_data,
        "next_node": "synthesis" 
    }