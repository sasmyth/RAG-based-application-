import requests

res = requests.post(
    "http://localhost:11434/api/generate",
    json={"model": "phi:latest", "prompt": "hello", "stream": False}
)

print(res.json())