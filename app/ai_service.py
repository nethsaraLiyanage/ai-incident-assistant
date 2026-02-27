import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_incident(description: str):
    system_prompt = """
    You are an expert IT incident management assistant.
    Analyze the incident and respond in JSON format with:
    - priority (Low, Medium, High, Critical)
    - category
    - possibleRootCause
    - recommendedAction
    """

    user_prompt = f"""
    Incident Description:
    {description}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0.3,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    )

    return response.choices[0].message.content