"""A complete AI agent in about 50 lines: two tools and a loop.

    python3 agent_min.py "Which student has the lowest attendance percentage?"

Run it from a folder that holds attendance.csv, such as ../lab1_agent_loop:

    cd ../lab1_agent_loop && python ../build_your_own/agent_min.py

The model is whatever llm.py points at; see README.md in this folder.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from llm import chat  # noqa: E402

MAX_STEPS = 8                                    # stop condition 1: a budget

# ---- the tools: plain Python functions -------------------------------------
def list_files():
    return os.listdir(".")

def read_file(path):
    with open(path) as f:
        return f.read()[:4000]                   # keep the context small

TOOLS = {"list_files": list_files, "read_file": read_file}

SYSTEM = """You are an agent. You can use these tools:
- list_files(): list files in the current folder
- read_file(path): read a text file
Never guess file names: call list_files first. If a tool returns an error,
read it and try again. Read the data before you answer.
Keep each thought to one short sentence.
Reply with ONE JSON object and nothing else, either
{"thought": "...", "tool": "list_files" or "read_file", "args": {...}}
or, when you are sure of the answer,
{"thought": "...", "answer": "..."}"""

# ---- the loop: think, act, observe -----------------------------------------
def run(goal):
    messages = [{"role": "system", "content": SYSTEM},
                {"role": "user", "content": goal}]
    for step in range(1, MAX_STEPS + 1):
        reply = chat(messages, json_mode=True)             # THINK
        messages.append({"role": "assistant", "content": reply})
        try:
            move = json.loads(reply)
        except json.JSONDecodeError:
            obs = "Error: reply was not valid JSON. Try again."
        else:
            print(f"\n[{step}] THOUGHT: {move.get('thought', '')}")
            if "answer" in move:                           # stop condition 2: done
                print(f"\nANSWER: {move['answer']}")
                return move["answer"]
            name, args = move.get("tool"), move.get("args") or {}
            print(f"    ACTION:  {name}({args})")
            try:
                obs = str(TOOLS[name](**args))             # ACT (the harness runs it)
            except Exception as e:                         # errors go back to the model
                obs = f"Error: {e!r}"
        print(f"    OBSERVE: {obs[:150]!r}")
        messages.append({"role": "user", "content": "Observation: " + obs})
    print("\nStopped: step budget used up.")


if __name__ == "__main__":
    run(" ".join(sys.argv[1:]) or "Which student has the lowest attendance percentage?")
