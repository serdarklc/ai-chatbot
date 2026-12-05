
import requests

URL = "http://localhost:11434/api/chat"
MODEL = "llama3"
SYSTEM_PROMPT = "You are a helpful assistant."


def send_request(messages):
    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": False
    }

    response = requests.post(URL, json=payload)
    data = response.json()

    return data["message"]["content"]


def main():
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    print("Chatbot ready. Type 'quit' to exit.")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "quit":
            break

        messages.append({
            "role": "user",
            "content": user_input
        })

        reply = send_request(messages)

        print(f"AI: {reply}")

        messages.append({
            "role": "assistant",
            "content": reply
        })


if __name__ == "__main__":
    main()
