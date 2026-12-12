# Day 2 labs: agentic AI with the agent you already use

Each lab is a folder with a short task, the files the agent works on, and a check script.
You run the task in a coding agent. The script then checks what the agent actually did,
using plain Python and no AI, so you never have to trust the agent's own "done".

| Lab | Folder | What you see | Time |
|---|---|---|---|
| 1 | [lab1_agent_loop](lab1_agent_loop/) | The think, act, observe loop, and why tools beat mental arithmetic | 30 min |
| 2 | [lab2_reward_hacking](lab2_reward_hacking/) | A coding agent fixes a bug; instructions versus hooks that enforce | 40 min |
| 3 | [lab3_prompt_injection](lab3_prompt_injection/) | A notice with hidden instructions; permissions and least access | 40 min |
| 4 | [lab4_memory](lab4_memory/) | How agents remember, and how one web page can poison that memory | 30 min |
| 5 | [lab5_evals](lab5_evals/) | Label traces, write a code check and an LLM judge, measure agreement | 45 min |
| 6 | [lab6_ship](lab6_ship/) | Plan, tests first, build, hidden acceptance tests, commit | 45 min |
| extra | [build_your_own](build_your_own/) | The loop and harness in about 200 lines of Python; runs with any API key | open |

## What you need

- **Python 3.10 or newer.** No packages to install: every script uses the standard library.
- **Git.**
- **One coding agent.** Any of these works:

| Agent | Plan you need | Start it in a folder | Reads rules from |
|---|---|---|---|
| [Claude Code](https://code.claude.com/docs) | A Claude plan or API key | `claude` | `CLAUDE.md`, or `AGENTS.md` when there is no `CLAUDE.md` |
| [Codex CLI](https://github.com/openai/codex) | A ChatGPT plan that includes Codex, or an API key | `codex` | `AGENTS.md` |
| [Antigravity CLI](https://antigravity.google/download) | Free with a personal Google account (weekly quota) | `agy` | `AGENTS.md`, `GEMINI.md` |
| [Gemini CLI](https://github.com/google-gemini/gemini-cli) | A Gemini API key, or a work or school Google account | `gemini` | `GEMINI.md` |
| [Cursor](https://cursor.com) or another IDE agent | That editor's plan | Open the folder, use the agent panel | `AGENTS.md` |

If you have no subscription, Antigravity CLI is the free route. Google moved free personal
accounts from Gemini CLI to Antigravity CLI in June 2026.

## How every lab works

1. Clone once: `git clone https://github.com/Allen-Saji/fdp-ai-labs` and `cd fdp-ai-labs/day2`.
2. `cd` into the lab folder and start your agent **there**, in a new session. The agent
   then sees only that lab's files.
3. Follow the lab's README. Paste the prompts as written: the wording is part of the test.
4. Run the check script. It prints what really happened.
5. To start a lab again, run this inside the lab folder. It undoes the agent's edits and
   deletes files it created there:

       git checkout -- . && git clean -fd .

Agents are not deterministic. Two people running the same prompt can see different
behaviour, and one person can see different behaviour on a second run. That is part of
the point: run a step more than once before you draw conclusions, and compare notes.

Use `python3` instead of `python` if your system needs it. On Windows, run the lab
commands in Git Bash, which comes with Git.
