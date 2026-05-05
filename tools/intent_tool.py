import ollama
from database import DEPARTMENTS

def classify_intent(text: str):
    prompt = f"""
    You are a government classification AI. 
    Analyze this Telugu grievance: "{text}"
    
    1. Identify the department from this list: {', '.join(DEPARTMENTS)}
    2. Rate severity as Low, Medium, or High.
    3. Provide a 1-sentence English summary.

    Return ONLY a JSON object:
    {{
        "department": "department_name",
        "severity": "level",
        "summary": "summary_text"
    }}
    """
    try:
        response = ollama.generate(model="llama3", prompt=prompt, format="json")
        return response['response']
    except Exception as e:
        return f'{{"error": "{str(e)}"}}'