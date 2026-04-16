from langchain_core.messages import SystemMessage, HumanMessage
from src.config import llm
from src.state import AgentState
from src.tools.forecast_tools import forecast_tools_list

# Bind the forecasting tool to the LLM
llm_with_forecast_tools = llm.bind_tools(forecast_tools_list)

def forecast_agent_node(state: AgentState) -> AgentState:
    """
    Translates user questions about the future into forecasting tool calls,
    runs the predictive model, and saves the data to the state.
    """
    print("[Forecasting Agent] Activating predictive models...")
    
    user_query = state["messages"][0].content 
    
    system_prompt = SystemMessage(content="""
    You are a Senior Predictive Data Scientist AI. 
    1. Read the user's query about future trends or predictions.
    2. Determine the metric they want to forecast (map 'revenue' to 'total_bill', 'gratuity' to 'tip').
    3. Use the predict_future_trend tool to generate the forecast.
    """)
    
    messages_to_pass = [system_prompt, HumanMessage(content=user_query)]
    response = llm_with_forecast_tools.invoke(messages_to_pass)
    
    extracted_data = ""
    if response.tool_calls:
        for tool_call in response.tool_calls:
            if tool_call["name"] == "predict_future_trend":
                tool_result = forecast_tools_list[0].invoke(tool_call["args"])
                extracted_data += f"FORECAST_RESULT: \n{tool_result}\n"
    else:
        extracted_data = "No forecasting tool was needed or executed."
        
    print(f"[Forecasting Agent] Extracted Data: {extracted_data.strip()}")
    
    return {
        "extracted_data": extracted_data,
        "next_node": "synthesis" 
    }