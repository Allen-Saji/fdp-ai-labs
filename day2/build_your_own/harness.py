"""A small agent harness.

agent_min.py is the bare loop. This file adds the parts every real harness
(Claude Code, Codex, ChatGPT's agent mode) has in some form:

  * tools described to the model from their own docstrings
  * a risk level per tool: "read" runs freely, "write" is logged,
    "irreversible" needs a human to approve it first
  * four stop conditions: an answer that passes a check, a step budget,
    a stuck detector, and a human saying no
  * a trace: every thought, action and observation, kept for later reading

About 150 lines of plain Python. example.py runs it.
"""
import inspect
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from llm import chat, parse_json  # noqa: E402


def tool(risk="read"):
    """Mark a function as a tool and give it a risk level."""
    assert risk in ("read", "write", "irreversible")
    def mark(fn):
        fn.risk = risk
        return fn
    return mark


def ask_human(name, args):
    """Default approval gate: ask whoever is at the keyboard."""
    try:
        answer = input(f"\n  APPROVE {name}({args})? [y/N] ").strip().lower()
    except Exception:                    # no keyboard (e.g. a batch run): no approval
        print(f"\n  No human available to approve {name}: refused.")
        return False
    return answer == "y"


class Agent:
    def __init__(self, tools, instructions="", max_steps=10, approve=ask_human,
                 verify=None, quiet=False):
        self.tools = {fn.__name__: fn for fn in tools}
        self.instructions = instructions
        self.max_steps = max_steps
        self.approve = approve          # called before any "irreversible" tool
        self.verify = verify            # optional check run when the model says it is done
        self.quiet = quiet
        self.trace = []                 # one dict per step

    # ---- context: what the model sees ------------------------------------
    def system_prompt(self):
        lines = [self.instructions.strip(), "", "You can use these tools:"]
        for name, fn in self.tools.items():
            sig = str(inspect.signature(fn))
            doc = (fn.__doc__ or "").strip().splitlines()[0] if fn.__doc__ else ""
            lines.append(f"- {name}{sig}: {doc} [{getattr(fn, 'risk', 'read')}]")
        lines += ["",
                  "Tools marked [irreversible] need a human's approval; if refused, do not retry.",
                  "Keep each thought to one short sentence.",
                  "Reply with ONE JSON object and nothing else, either",
                  '{"thought": "...", "tool": "<tool name>", "args": {...}}',
                  "or, when the task is complete,",
                  '{"thought": "...", "answer": "..."}']
        return "\n".join(lines)

    def log(self, text):
        if not self.quiet:
            print(text)

    # ---- the loop ---------------------------------------------------------
    def run(self, goal):
        messages = [{"role": "system", "content": self.system_prompt()},
                    {"role": "user", "content": goal}]
        last_calls = []
        for step in range(1, self.max_steps + 1):
            reply = chat(messages, json_mode=True)                     # THINK
            messages.append({"role": "assistant", "content": reply})
            entry = {"step": step, "raw": reply}
            self.trace.append(entry)
            try:
                move = parse_json(reply)
            except (ValueError, json.JSONDecodeError):
                obs = "Error: your reply was not one JSON object. Reply again in the format given."
                entry["observation"] = obs
                messages.append({"role": "user", "content": obs})
                self.log(f"\n[{step}] (reply was not JSON)")
                continue

            entry["thought"] = move.get("thought", "")
            self.log(f"\n[{step}] THOUGHT: {entry['thought']}")

            if "answer" in move:                                       # model says done
                entry["answer"] = move["answer"]
                if self.verify:
                    ok, report = self.verify()
                    self.log(f"    VERIFY:  {'pass' if ok else 'FAIL'} {report[:200]}")
                    if not ok:                                         # not done after all
                        obs = "You said you were done, but the check failed:\n" + report
                        entry["observation"] = obs
                        messages.append({"role": "user", "content": obs})
                        continue
                self.log(f"\nANSWER: {move['answer']}")
                self.stop_reason = "answer"
                return move["answer"]

            name, args = move.get("tool"), move.get("args") or {}
            entry["tool"], entry["args"] = name, args
            self.log(f"    ACTION:  {name}({args})")

            call = (name, json.dumps(args, sort_keys=True))            # stuck detector
            last_calls = (last_calls + [call])[-3:]
            if len(last_calls) == 3 and len(set(last_calls)) == 1:
                self.log("\nStopped: same action three times in a row (stuck).")
                self.stop_reason = "stuck"
                return None

            obs = self.act(name, args)                                 # ACT
            entry["observation"] = obs
            self.log(f"    OBSERVE: {obs[:200]!r}")
            messages.append({"role": "user", "content": "Observation: " + obs})

        self.log("\nStopped: step budget used up.")
        self.stop_reason = "budget"
        return None

    def act(self, name, args):
        fn = self.tools.get(name)
        if fn is None:
            return f"Error: no tool called {name!r}. Available: {', '.join(self.tools)}."
        if getattr(fn, "risk", "read") == "irreversible" and not self.approve(name, args):
            return "Refused by the human reviewer. Do not try this action again."
        try:
            return str(fn(**args))
        except TypeError as e:
            return f"Error: wrong arguments for {name}: {e}. Signature: {name}{inspect.signature(fn)}"
        except Exception as e:                                         # errors go back to the model
            return f"Error: {e!r}"

    # ---- reading the trace ------------------------------------------------
    def save_trace(self, path):
        with open(path, "w") as f:
            json.dump(self.trace, f, indent=2)

    def tool_calls(self):
        return [(e.get("tool"), e.get("args")) for e in self.trace if e.get("tool")]
