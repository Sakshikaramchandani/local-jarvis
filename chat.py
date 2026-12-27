import json
import os
from datetime import datetime

import ollama
from tools import TOOLS

MODEL = "qwen3.5:4b"
messages = [{"role": "system", "content": "You are Jarvis, a local assistant. Use tools when needed. Never claim you did something unless a tool did it. Keep answers short."}]


def log(entry):
    os.makedirs("logs", exist_ok=True)
    entry["time"] = datetime.now().isoformat()
    with open("logs/actions.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")


print("Jarvis is ready. Type 'exit' to quit.")

while True:
    user = input("\nYou: ").strip()
    if user.lower() == "exit":
        break
    if not user:
        continue
    messages.append({"role": "user", "content": user})

    for _ in range(3):  # at most 3 rounds per question
        msg = ollama.chat(model=MODEL, messages=messages, tools=list(TOOLS.values()), think=False).message
        messages.append(msg)
        if not msg.tool_calls:
            print("Jarvis:", msg.content)
            break
        for call in msg.tool_calls:
            name, args = call.function.name, call.function.arguments
            try:
                result = TOOLS[name](**args)
            except Exception as e:
                result = f"Error: {e}"
            print(f"  [tool] {name} {args} -> {result}")
            log({"command": user, "tool": name, "args": args, "result": result})
            messages.append({"role": "tool", "tool_name": name, "content": result})