
import os
from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS  # Import the tools from the tools.py file

# Load environment variables from the .env file
load_dotenv()

# Initialize the OpenAI client using API configuration
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

# Send a request to the LLM with streaming enabled
stream = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[
        {
            "role": "user",
            "content": "Tell me the weather of Pune and weather of Delhi."
        }
    ],
    tools=TOOLS,
    stream=True  # Receive the response in small chunks instead of all at once
)

full_response = ""

# Iterate over each chunk as the model generates the response
for chunk in stream:

    if not chunk.choices:
        continue  # Skip chunks that don't contain any choices
    
    # Extract the newly generated text from the current chunk
    delta = chunk.choices[0].delta

    if delta.tool_calls:
        print(delta.tool_calls, end="", flush=True)

    # Check whether the chunk contains actual text
#     if delta:

#         # Print text immediately without adding a new line after each chunk
#         print(delta, end="", flush=True)
#         full_response += delta

# print("\n\nFull response:", full_response)  # Print the complete response after streaming is done
# print(full_response)  # I will send this to LLM for history.
