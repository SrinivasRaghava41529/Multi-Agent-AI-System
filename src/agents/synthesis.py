from pydantic import BaseModel, Field
from langchain_core.messages import SystemMessage, HumanMessage
from src.config import llm
from src.state import AgentState
import json

# 1. Define the strict JSON structure for our React front-end
class FinalReport(BaseModel):
    executive_summary: str = Field(
        description="A 1-2 sentence high-level summary of the findings."
    )
    key_metrics: list[str] = Field(
        description="A list of 2-3 specific data points or metrics extracted from the raw data."
    )
    strategic_recommendation: str = Field(
        description="A clear, actionable recommendation based solely on the data."
    )

# 2. Force the LLM to output ONLY this JSON structure
structured_synthesis_llm = llm.with_structured_output(FinalReport)

def synthesis_node(state: AgentState) -> AgentState:
    """
    Takes raw data and synthesizes it into a strict JSON payload 
    for consumption by downstream dashboards or APIs.
    """
    print("\n[Synthesis Agent] Compiling JSON payload...")
    
    user_query = state["messages"][0].content
    raw_data = state.get("extracted_data", "No data was retrieved.")
    
    system_prompt = SystemMessage(content="""
    You are a Senior Executive Advisor API. 
    Your job is to read the raw data and populate the JSON response exactly as requested.
    Do NOT invent data. If no data is available, populate the fields stating that.
    """)
    
    prompt_context = f"""
    Original Question: {user_query}
    Raw Data: {raw_data}
    """
    
    messages_to_pass = [system_prompt, HumanMessage(content=prompt_context)]
    
    # 3. Generate the structured response
    response = structured_synthesis_llm.invoke(messages_to_pass)
    
    # 4. Print the clean JSON to the terminal
    print("\n================ PRODUCTION JSON PAYLOAD ================\n")
    # Convert the Pydantic object back to a standard JSON string for display
    print(json.dumps(response.model_dump(), indent=2))
    print("\n=========================================================\n")
    
    # In a real app, this JSON is what your Python backend would return to the React frontend
    return {"messages": [HumanMessage(content=json.dumps(response.model_dump()))]}