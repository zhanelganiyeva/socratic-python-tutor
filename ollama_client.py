import requests
import time

question = input()
start = time.time()
response = (
    requests.post(  # send post requests to the server (in our case server - ollama)
        "http://localhost:11434/api/generate",  # address of ollama api
        json={
            "model": "qwen3.5:4b",
            "prompt": question,
            "stream": False,
            "think": False,  # i don't want the model to think
        },
    )
)
end = time.time()
answer = response.json()["response"]

print(answer)
print("seconds:", round(end - start, 2))
print("chars:", len(answer))
