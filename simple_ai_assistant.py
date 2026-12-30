
import json
import os

from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS, FUNCTION_NAME_TO_FUNCTION_MAP

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

messages = [
    {
        "role": "system",
        "content": (
            "Act like a humble assistant. "
            "Answer general questions, and if you don't know the answer, say 'I don't know'. "
            "Use a tool ONLY when the user asks for current time, the weather, or their city. "
            "Keep answers under 60 words."

        )
    }
]

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages,
        tools=TOOLS
    )

    #print("Assistant (raw):", str(response))

    msg = response.choices[0].message

    # Handle tool calls
    while msg.tool_calls:

        messages.append(msg)

        for tool_call in msg.tool_calls:

            func_name = tool_call.function.name
            print(f"Calling tool: {func_name}")

            fn = FUNCTION_NAME_TO_FUNCTION_MAP.get(func_name)

            try:
                func_args = json.loads(
                    tool_call.function.arguments or "{}"
                )
                if fn is None:
                    result = f"Function {func_name} not found"
                else:
                    result = fn(**func_args)
            except json.JSONDecodeError as e:
                result = f"Tool error: invalid JSON arguments ({e.msg})"
            except Exception as e:
                result = f"Tool error: {str(e)}"

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result)
            })

        # Send tool results back to the LLM
        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=messages,
            tools=TOOLS
        )

        msg = response.choices[0].message

    # Save assistant response
    messages.append({
        "role": "assistant",
        "content": msg.content or ""
    })

    print("Assistant:", msg.content or "")
