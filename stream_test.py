
import os
from openai import OpenAI
from dotenv import load_dotenv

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
            "content": "Explain what an API is in 100 words. No need to mention the number of words used."
        }
    ],
    stream=True  # Receive the response in small chunks instead of all at once
)

full_response = ""

# Iterate over each chunk as the model generates the response
for chunk in stream:

    if not chunk.choices:
        continue  # Skip chunks that don't contain any choices
    
    # Extract the newly generated text from the current chunk
    piece = chunk.choices[0].delta.content

    # Check whether the chunk contains actual text
    if piece:

        # Print text immediately without adding a new line after each chunk
        print(piece, end="", flush=True)
        full_response += piece

print("\n\nFull response:", full_response)  # Print the complete response after streaming is done
print(full_response)  # I will send this to LLM for history.
