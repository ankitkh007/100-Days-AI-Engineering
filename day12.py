from langchain_core.messages import HumanMessage, ToolMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama


@tool
def multiply(a: int, b: int) -> int:
    """Multiply two integers and return their product."""

    return a * b


model = ChatOllama(
    model="qwen3:1.7b",
    temperature=0
)

model_with_tools = model.bind_tools([multiply])


messages = [
    HumanMessage(
        content="Use the multiplication tool to calculate 237 × 481."
    )
]

# First LLM call
response = model_with_tools.invoke(messages)

messages.append(response)

if response.tool_calls:

    tool_call = response.tool_calls[0]

    if tool_call["name"] != multiply.name:
        raise ValueError("Unknown tool requested")

    # Execute the requested function
    result = multiply.invoke(tool_call["args"])

    # Return tool result to the LLM
    messages.append(
        ToolMessage(
            content=str(result),
            tool_call_id=tool_call["id"]
        )
    )

    # Second LLM call
    final_response = model.invoke(messages)

    print(final_response.content)

else:
    print(response.content)