# Hands-on labs: Generative AI and Agentic AI

Labs that go with a two-day faculty development programme on generative AI (Day 1) and
agentic AI (Day 2). Day 1 runs in Google Colab and any chat app. Day 2 runs in the coding
agent you already use (Claude Code, Codex, Antigravity, Gemini CLI or Cursor), with check
scripts that verify what the agent really did.

Nothing here needs a paid plan beyond what you already have. If you have no AI
subscription at all, the free routes are noted in each section.

## Day 1: Generative AI

| Lab | What you do | Time |
|---|---|---|
| 1. Inside next-token prediction [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Allen-Saji/fdp-ai-labs/blob/main/day1/01_next_token.ipynb) | Open up a 0.6B-parameter model, see the probability it gives every next token, write generation as a loop, change temperature, and watch it continue a false premise | 30 min |
| 2. Tokens, cost and the context window [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Allen-Saji/fdp-ai-labs/blob/main/day1/02_tokens.ipynb) | Count tokens for one message in English, Hindi and Marathi with three tokenizers, then turn the counts into rupees and context-window space | 20 min |
| 3. [Prompt well, then check the output](day1/03_check_the_model/) | In any chat app: a structured prompt, references checked against the DOI registries, and extracted fields checked by code | 40 min |

Labs 1 and 2 run on Colab's free CPU: click the badge, then run the cells in order with
Shift+Enter. You need a Google account and nothing else. Lab 3 needs a chat app (the free
tier of any is fine) and Python.

## Day 2: Agentic AI

Start with [`day2/README.md`](day2/README.md): it lists the agents that work and how
every lab runs.

| Lab | What you do | Time |
|---|---|---|
| 1. [Watch the loop, then check the answer](day2/lab1_agent_loop/) | Read an agent's think, act, observe steps, check its answers with code, and see what changes when it may not compute | 30 min |
| 2. [A coding agent and the temptation to cheat](day2/lab2_reward_hacking/) | Fix a bug with an agent, make the task impossible and watch for reward hacking, then compare an instruction with a hook | 40 min |
| 3. [Permissions, least access and a poisoned notice](day2/lab3_prompt_injection/) | An agent with an email tool reads a notice carrying hidden instructions; approval gates, least access, and rules inside the tool | 40 min |
| 4. [How memory works and gets poisoned](day2/lab4_memory/) | Find your agent's memory files, watch a web page plant a false rule in them, and defend the write path | 30 min |
| 5. [Error analysis and an LLM judge](day2/lab5_evals/) | Label 12 FAQ-bot traces, catch one failure with code, run a pass/fail judge, and measure how often it agrees with you | 45 min |
| 6. [Plan, test first, build, ship](day2/lab6_ship/) | Take a feature from spec to commit with an agent, then run acceptance tests it never saw | 45 min |
| [Build your own](day2/build_your_own/) | The agent loop and harness as plain Python, to read with your agent or run with any API key | open |

You need Python 3.10+, Git and one coding agent. No packages to install. If you have no
subscription, Antigravity CLI is free with a personal Google account.

## Solutions

[`solutions/`](solutions/) has the Lab 5 label key and a reference implementation for
Lab 6. Try each lab first.

## Licence

MIT. Student names, emails, attendance figures and handbook rules in the data files are
invented.
