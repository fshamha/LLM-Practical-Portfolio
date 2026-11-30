from langchain_ollama import ChatOllama

# Connect to the model running in Ollama.
llm = ChatOllama(
    model="llama3.2:3b",
    base_url="http://localhost:11434",
    temperature=0,
)

print("Sending a message to the model...")

response = llm.invoke("Explain what an AI agent is in one simple sentence.")

print("\nModel response:")
print(response.content)
