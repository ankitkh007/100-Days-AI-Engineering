from langchain_ollama import ChatOllama

model = ChatOllama(model="gemma3:1b")

response = model.invoke("Explain artificial intelligence.")

print(response.content)