from langchain_core.tools import tool
import sqlite3
import pandas as pd
import json

@tool
def predict_future_trend(target_column: str) -> str:
    """
    Analyzes historical database records to predict future performance.
    
    CRITICAL DATA DICTIONARY:
    - target_column (TEXT): The metric to forecast. Allowed values MUST be exactly: 'total_bill', 'tip', or 'size'.
    
    Args:
        target_column (str): The specific database column to forecast.
    """
    print(f"\n[Tool Execution] Running Forecast Model on: {target_column}")
    
    try:
        # Connect to our local database
        conn = sqlite3.connect("enterprise.db")
        
        # Load the specific column into a Pandas DataFrame
        df = pd.read_sql_query(f"SELECT {target_column} FROM sales", conn)
        conn.close()
        
        if df.empty:
            return json.dumps({"status": "error", "message": "No data found to forecast."})
            
        # --- Simplified Forecasting Logic ---
        # Calculate the historical baseline (all time average)
        historical_avg = df[target_column].mean()
        
        # Calculate the recent trend (average of the last 20 records)
        recent_avg = df[target_column].tail(20).mean()
        
        # Calculate the growth percentage
        growth_rate = ((recent_avg - historical_avg) / historical_avg)
        
        # Predict the next period by applying the growth rate to the recent average
        predicted_next_value = recent_avg * (1 + growth_rate)
        
        # Format the result nicely
        result = {
            "metric_analyzed": target_column,
            "historical_average": round(historical_avg, 2),
            "recent_trend_average": round(recent_avg, 2),
            "projected_growth_rate": f"{round(growth_rate * 100, 2)}%",
            "forecasted_next_value": round(predicted_next_value, 2)
        }
        
        return json.dumps({"status": "success", "forecast_data": result})
        
    except Exception as e:
        return json.dumps({"status": "error", "message": str(e)})

forecast_tools_list = [predict_future_trend]