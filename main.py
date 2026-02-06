import subprocess
import json
from dotenv import load_dotenv
from langchain_ollama import OllamaLLM

load_dotenv()

# Interact with k8s-mcp server via stdio
# def call_k8s_mcp(request):
#     process = subprocess.Popen(
#         ["docker", "exec", "-i", "k8s-mcp", "cat"],
#         stdin=subprocess.PIPE,
#         stdout=subprocess.PIPE,
#         stderr=subprocess.PIPE,
#         text=True
#     )
#     stdout, stderr = process.communicate(input=json.dumps(request))
#     return json.loads(stdout) if stdout else None




# # Example usage
llm = OllamaLLM(
    model="llama3.2:1b",
    temperature=0.7,
    num_predict=256,
    base_url="http://localhost:11434")
response = llm.invoke("what is 10% of 300")


print(response)
