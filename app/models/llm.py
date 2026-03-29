# models/llm.py
# from groq import Groq

# def get_llm():
#     client = Groq(api_key="YOUR_API_KEY")
#     return client


import requests

def call_llm(prompt):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "phi",
            "prompt": prompt,
            "stream": False
        }
    )
    
    return response.json()["response"]



#call_llm("What is netstat?")