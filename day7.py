# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI

# load_dotenv()

# model = ChatGoogleGenerativeAI(
#     model="gemini-3.5-flash-lite"
# )
# from langchain_core.messages import (
#     SystemMessage,
#     HumanMessage,
#     AIMessage
# )

# '''
# response = messages = [
#     SystemMessage(
#         content="You are a strict technical interviewer. Answer in one sentence."
#     ),

#     HumanMessage(
#         content="What is an LLM?"
#     )
# ]

# response = model.invoke(messages)

# print(response.content)
# '''

# messages = [
#     HumanMessage(
#         content="My favourite programming language is Python."
#     )
# ]

# response1 = model.invoke(messages)

# print("\n--------------------------------------------")
# print(response1)
# print("\n--------------------------------------------\n")

# messages.append(response1)

# print("\n--------------------------------------------")
# print(messages)
# print("\n--------------------------------------------\n")

# messages.append(
#     HumanMessage(
#         content="What is my favourite programming language?"
#     )
# )

# response2 = model.invoke(messages)

# print(response2.content)


from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

history = [
    SystemMessage(
        content="You are an AI engineering teacher. Explain everything in simple Hinglish."
    )
]

while True:

    question = input("You: ")

    if question.lower() == "exit":
        break

    history.append(
        HumanMessage(content=question)
    )

    response = model.invoke(history)

    print("AI:", response.content)

    history.append(response)

    print("Token usage:", response.usage_metadata)