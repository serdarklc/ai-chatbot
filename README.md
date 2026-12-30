# Local AI Chatbot

A Python command-line chatbot that runs Llama 3 locally through [Ollama](https://ollama.com/download). Ask a follow-up question and the chatbot sends the earlier turns along with it. Each run starts a fresh conversation.

I built this project to learn how a chat client manages conversation history and communicates with a local language model over HTTP.

## Quick start

Install Python 3, Git and Ollama. Start the Ollama app, or run `ollama serve` in a separate terminal if the service is not already running.

### 1. Download the model

```sh
ollama pull llama3
```

### 2. Set up the Python environment

```sh
git clone https://github.com/serdarklc/ai-chatbot.git
cd ai-chatbot
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests
```

On Windows PowerShell, use `py -m venv .venv` and `.\.venv\Scripts\Activate.ps1` for the environment steps.

### 3. Start chatting

```sh
python chatbot.py
```

Type `quit` to exit. No API key is required.

## Try a two-turn conversation

This example checks whether the model can use information from an earlier turn. Actual replies may vary.

```text
Chatbot ready. Type 'quit' to exit.
You: My name is Sam. Reply with just OK.
AI: OK
You: What is my name? Reply with just the name.
AI: Sam
You: quit
```

Restart the script and ask the same question without introducing yourself. The client no longer sends the earlier conversation.

## How it works

1. `main()` starts a message list with the system prompt and appends each user message.
2. `send_request()` posts the model name and full message list to Ollama's `/api/chat` endpoint.
3. With `stream=False`, the client waits for the complete reply and reads `message.content` from the JSON response.
4. The client prints the reply and appends it as an assistant message for the next turn.

## Configuration

Edit the constants in [chatbot.py](chatbot.py) before starting a new session.

| Constant | Default | Purpose |
| --- | --- | --- |
| `MODEL` | `llama3` | Use a model installed locally. Run `ollama list` to see available names. |
| `SYSTEM_PROMPT` | `You are a helpful assistant.` | Set the assistant's initial instructions. |
| `URL` | `http://localhost:11434/api/chat` | Set the Ollama chat endpoint. |

## Troubleshooting and limits

- **Connection refused** — Start Ollama and check that the service address matches `URL`.
- **Missing model or `KeyError: 'message'`** — Check `ollama list` first. The client assumes a successful response, so an API error can surface as a missing field.
- **Long conversations** — The client keeps the full history in memory and resends it on each turn. It does not trim messages to fit the model's context window.
- **Slow or interrupted requests** — The current client has no explicit timeout or retry logic.
