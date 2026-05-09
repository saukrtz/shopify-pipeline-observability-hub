import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def generate_dashboard_code(prompt):
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    
    system_prompt = """
    You are a Senior Data Engineer specializing in Streamlit and E-Commerce observability.
    Generate clean, professional, and production-ready Python code for a Streamlit dashboard.
    Use best practices: 
    - Use st.set_page_config
    - Use professional HSL colors and sleek dark mode aesthetics where possible.
    - Organize with st.columns for metrics.
    - Include data validation and error handling for JSON loading.
    - Ensure the code is self-contained.
    """
    
    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
        temperature=0.1,
        max_tokens=2048
    )
    
    return completion.choices[0].message.content

if __name__ == "__main__":
    initial_prompt = """
    Generate a Streamlit dashboard for monitoring ETL pipelines.
    Read data from 'metadata.json'.
    
    Features to include:
    - Title: Pipeline Health Dashboard
    - Status cards (Total, Success, Failed) using st.metric
    - A summary table (st.dataframe)
    - Last execution time display
    - Row count metrics
    - Failure alerts (st.error) if any status is 'Failed'
    
    The metadata.json has this structure:
    [{"pipeline": "name", "status": "Success/Failed", "last_run": "timestamp", "row_count": N}]
    """
    
    code = generate_dashboard_code(initial_prompt)
    
    # Extract code between ```python and ```
    if "```python" in code:
        code = code.split("```python")[1].split("```")[0].strip()
    elif "```" in code:
        code = code.split("```")[1].split("```")[0].strip()
        
    with open("app.py", "w") as f:
        f.write(code)
    print("app.py has been generated successfully.")
