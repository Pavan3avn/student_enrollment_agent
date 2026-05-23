# Student Enrollment Agent

A conversational AI assistant that helps students explore university programs, check application deadlines, and look up application status using tool-backed responses and multi-turn session memory.

## Prerequisites

- **Docker** (recommended), or **Python 3.11+**
- An [OpenAI API key](https://platform.openai.com/api-keys)

## Environment setup

1. Copy the environment template:

   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and set your API key:

   ```bash
   OPENAI_API_KEY=sk-your-key-here
   ```

## Run with Docker

Build the image:

```bash
docker build -t student-enrollment-agent .
```

Run interactively (stdin attached for the chat loop):

```bash
docker run -it --rm --env-file .env student-enrollment-agent
```

Run the automated 5-turn demo:

```bash
docker run --rm --env-file .env --entrypoint python student-enrollment-agent demo_conversation.py
```

## Run locally

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # then edit .env
python main.py
```

Run the 5-turn assignment demo:

```bash
python demo_conversation.py
```

Output is printed to the terminal and saved to `demo_conversation_log.txt`.

## Project structure

| File | Description |
|------|-------------|
| `main.py` | Agent setup and interactive CLI |
| `tools.py` | LangChain tools (`get_program_info`, `get_deadlines`, `check_application_status`) |
| `data.py` | Mock program, deadline, and application data |
| `prompts.py` | System prompt (tool use, memory, escalation rules) |
| `demo_conversation.py` | Automated 5-turn test script |
| `PROCEDURE.md` | Assignment procedure and design document |

## Usage

- Type your questions at the `User:` prompt.
- Type `exit` or `quit` to end the session.
- The agent remembers context within a session via LangGraph's `MemorySaver` and a stable `thread_id`.

## Submission package

Include: source files, `PROCEDURE.md`, `README.md`, `Dockerfile`, `.env.example`, and `demo_conversation_log.txt`. Do **not** commit `.env` or `test_env/`.
