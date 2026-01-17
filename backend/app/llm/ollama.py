# app/llm/ollama.py
import requests

def call_llm(prompt: str) -> str:
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3:8b",
            "prompt": prompt,
            "stream": False
        }
    )

    output = response.json().get("response", "")
    print("🔍 LLM RAW OUTPUT:\n", output)   # 👈 ADD THIS
    return output.strip()
