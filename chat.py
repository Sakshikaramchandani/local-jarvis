import ollama

MODEL = "qwen3.5:4b"
messages = [{"role": "system", "content": "You are Jarvis, a helpful local assistant. Keep answers short."}]

print("Jarvis is ready. Type 'exit' to quit.")

while True:
    user = input("\nYou: ").strip()
    if user.lower() == "exit":
        break
    if not user:
        continue

    messages.append({"role": "user", "content": user})
    print("Jarvis: ", end="", flush=True)

    reply = ""
    for chunk in ollama.chat(model=MODEL, messages=messages, think=False, stream=True):
        text = chunk["message"]["content"]
        print(text, end="", flush=True)
        reply += text
    print()

    messages.append({"role": "assistant", "content": reply})