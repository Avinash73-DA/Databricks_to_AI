import os
import sys
import requests
from dotenv import load_dotenv
from llm_client import LLM
from databricks import Databricks
from validation import Validation

def main():
    load_dotenv("E:\Vs Code\Databricks_api\cred.env")

    d_key = os.getenv("api_key")
    gemini_key = os.getenv("gemini_api_key")
    warehouse_id = os.getenv("warehouse_id")
    query_statement = "SELECT * FROM cta_project.gold.hourly_route_performance_gold LIMIT 2"
    
    ### Setting up Instance of Object
    db = Databricks(d_key,warehouse_id,query_statement)
    ai = LLM(gemini_key)
    val = Validation()
    
    ### Step 1
    sql_output = db.execute_query()
    
    ### Step 2
    parsed_output = val.join_data(sql_output)
    
    ### Step 3
    Prompt = f"Summarize the Data in 2 Sentence: {parsed_output}"
    
    gemini_output = ai.gemini_2_flash(Prompt)
    print(gemini_output)
    
if __name__ == "__main__":
    main()


    