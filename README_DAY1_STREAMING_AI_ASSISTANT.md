# Day 1: Streaming AI Assistant — Explained Like You're 10

This repo is a small Python learning project. It asks a local AI model questions, remembers the conversation, can use two tools, and experiments with streaming answers.

Think of it as a toy robot:

- **The AI model** is the robot's brain.
- **Python files** are the robot's instructions.
- **`.env`** is the robot's settings card.
- **Tools** are the robot's extra abilities.
- **Streaming** means the robot speaks while it is still thinking, instead of waiting to finish the whole sentence.

## The main project files

### `simple_ai_assistant.py` — the working chat assistant

This is the most complete program in the repo.

It:

1. Loads settings from `.env`.
2. Creates an OpenAI-compatible client for the local model.
3. Gives the AI a system instruction.
4. Keeps a conversation list so the AI can remember earlier messages.
5. Reads your question from the terminal.
6. Sends the conversation to the AI.
7. Lets the AI ask to use a tool.
8. Runs the tool and sends the result back to the AI.
9. Prints the final answer.

Type `exit` or `quit` to stop.

The conversation memory is only in the Python list called `messages`. If you close the program, the memory disappears.

### `tools.py` — the robot's extra abilities

This file defines two real tools:

- `get_current_time()` — returns the computer's current date and time.
- `get_city_weather(city)` — asks `wttr.in` for current weather in a city. If no city is given, it uses Bangalore.

It also defines:

- `TOOLS` — a list describing the tools to the AI in a format the AI can understand.
- `FUNCTION_NAME_TO_FUNCTION_MAP` — a lookup table that connects a tool name to the Python function that should run.

The AI does not run tools by magic. It says, “I want to use this tool with these arguments,” and `simple_ai_assistant.py` reads that request and runs the matching Python function.

### `stream_test.py` — the first streaming experiment

This is a small test for normal text streaming.

It asks the model:

> Explain what an API is in 100 words.

`stream=True` tells the API to send the answer in small pieces. The loop prints each piece immediately, so the answer appears word-by-word or chunk-by-chunk.

It also collects all pieces in `full_response`. The final result is printed twice at the end, which is just a learning experiment.

### `streams_tools_test.py` — streaming plus tools experiment

This test asks the model for weather in Pune and Delhi with streaming enabled.

It imports `TOOLS` from `tools.py`, so the model is allowed to request weather tools. When a streamed chunk contains tool-call information, it prints that raw information.

This file is an experiment, not a finished assistant:

- It only prints tool-call chunks.
- It does not execute the weather tools.
- It does not send tool results back to the model.
- It does not build a final weather answer.

### `tools.txt` — an old Python draft saved as a `.txt` file

This file contains Python code, but its name ends in `.txt`, so it is not a normal Python module.

It is an earlier version of a chat assistant with memory and tool calling. It is mostly a learning draft:

- It uses `messages` to remember conversation history.
- It asks the model to use tools.
- It runs tools and adds results to the conversation.
- It makes a second API call after tool results.
- It has a few incomplete or incorrect parts, such as using `tool_id` instead of the expected `tool_call_id`.
- Its final assistant message append is outside the loop.

Because of these issues, `simple_ai_assistant.py` is the better reference file.

### `.env` — settings card

This file stores configuration:

- `BASE_URL` — where the OpenAI-compatible API is reachable.
- `API_KEY` — the API key value.
- `MODEL` — the model name to use.

The current `BASE_URL` points to `http://127.0.0.1:11434/v1/`, which is a local Ollama-style server. `API_KEY` currently contains a placeholder, and `MODEL` is `qwen3:0.6b`.

Never put real private keys or passwords into a repo. A real key should stay secret and should normally be ignored by Git.

### `readme.md` — the older setup guide

This is the original Day 1 setup note. It explains virtual environments, VS Code interpreter selection, package installation, and useful commands.

It is still useful for Windows + Git Bash setup, but it is not a complete guide to the current AI assistant:

- It says to install NumPy, pandas, matplotlib, Jupyter, and scikit-learn, but the current assistant mainly needs `openai`, `python-dotenv`, and `requests`.
- It mentions `requirements.txt`, but that file does not exist in this repo.
- It says to run `main.py`, but there is no `main.py`.
- It does not explain streaming or the current tool files.

This new README fills in the current project story. The old `readme.md` remains because it is a useful setup history.

## Generated folders and Git files

### `venv/` — the virtual environment

This folder contains a private Python environment for this project. It has:

- A Python executable.
- Installed packages such as `openai`, `dotenv`, `requests`, `pip`, and their dependencies.
- Activation scripts for Windows/Git Bash.
- Generated package metadata and compiled files.

You normally do not edit or commit `venv`. It is large, machine-specific, and can be recreated with `python -m venv venv`.

Inside `venv`, `.gitignore` contains `*`, which tells Git to ignore everything in that folder.

### `.git/` — Git's repository memory

This hidden folder stores Git history, branches, commits, the current index, and repository settings. It is not part of the Python application.

### `__pycache__/` — Python's compiled cache

This folder contains compiled `.pyc` files created when Python imports modules. It is generated automatically and normally should not be committed.

The current cache file is `tools.cpython-314.pyc`, created from `tools.py`.

### `venv/.gitignore`

This small file tells Git to ignore every file inside `venv`.

## What is missing

The repo currently has no root `.gitignore`, no `requirements.txt`, and no `main.py`.

For a cleaner project, a root `.gitignore` should normally ignore:

- `.env`
- `venv/`
- `__pycache__/`
- `*.pyc`

The current `.env` contains a placeholder API key, but real secrets should never be committed.

## How the main assistant works

The flow is:

```text
You type a question
    ↓
messages list gets your question
    ↓
AI model receives the conversation + tool descriptions
    ↓
AI either writes an answer or asks for a tool
    ↓
If a tool is requested:
    Python runs the matching function
    Tool result is added to messages
    AI receives the result and writes a final answer
    ↓
Final answer is printed
```

The AI is stateless, which means it does not naturally remember old questions. The `messages` list is the project's homemade memory. Every API request sends the whole conversation list again.

## Streaming in one simple idea

Normal response:

```text
Wait... wait... wait... [full answer appears]
```

Streaming response:

```text
[piece] [piece] [piece] [piece] [full answer appears over time]
```

The model sends small chunks as it creates them. `stream_test.py` prints those chunks immediately. This feels faster and more interactive, even if the final answer takes the same total time.

## Running the project

From Git Bash on Windows:

```bash
source venv/Scripts/activate
python simple_ai_assistant.py
```

The local model server must already be running because `BASE_URL` points to local port `11434`.

The current project imports:

- `openai`
- `python-dotenv`
- `requests`

The virtual environment already contains these packages, but a fresh machine would need to install them.

## Quick file map

| File or folder | Simple explanation |
|---|---|
| `simple_ai_assistant.py` | Main chat assistant with memory and tools |
| `tools.py` | Current time and weather tools + tool descriptions |
| `stream_test.py` | Basic text streaming test |
| `streams_tools_test.py` | Streaming tool-call experiment |
| `tools.txt` | Old assistant draft saved with the wrong file extension |
| `.env` | Local API settings |
| `readme.md` | Older Windows setup guide |
| `venv/` | Generated virtual environment and installed packages |
| `.git/` | Git history and repository metadata |
| `__pycache__/` | Generated Python compiled cache |

## The learning path

If you are new, read the files in this order:

1. `tools.py` — learn what extra abilities exist.
2. `stream_test.py` — learn the simplest streaming loop.
3. `simple_ai_assistant.py` — learn memory, tools, and the full assistant flow.
4. `streams_tools_test.py` — see the unfinished streaming-tool experiment.
5. `tools.txt` — compare the old draft with the newer main assistant.

The repo is a learning notebook, not a finished production app. Some files are experiments, some are old drafts, and some are generated folders. That is normal for a Day 1 project.
