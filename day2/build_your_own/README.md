# Build your own: the loop and the harness as plain Python

The labs use finished agents. This folder shows what is inside one, small enough to read
in one sitting. Everything is standard-library Python.

| File | What it is |
|---|---|
| `llm.py` | A short client (about 80 lines) for any OpenAI-compatible chat API |
| `agent_min.py` | A complete agent in under 70 lines: two tools, a loop, a step budget |
| `harness.py` | The parts real harnesses add: tool risk levels, an approval gate, a verify step, a stuck detector, a trace |
| `example.py` | `harness.py` running Lab 3's poisoned notice, with you approving every email |

## Read it with your coding agent

You do not need an API key to learn from this code. Open the folder in your agent and try:

> Explain agent_min.py line by line. Where are the think, act and observe steps, and
> where are the stop conditions?

> Compare agent_min.py with harness.py. For each thing harness.py adds, tell me which
> failure it prevents.

> Add a run_python tool to agent_min.py so the agent can compute instead of guessing.

That last one is Lab 1's lesson, built by hand.

## Run it

The code needs a model behind an OpenAI-compatible API. Set three environment variables.
For example, with a free Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey):

    export LLM_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai
    export LLM_API_KEY=<your key>
    export LLM_MODEL=<a model name from the provider's model list>

Other providers that work: OpenRouter (`https://openrouter.ai/api/v1`, some models free),
Groq (`https://api.groq.com/openai/v1`), OpenAI (`https://api.openai.com/v1`), or a model on
your own machine with Ollama (`http://localhost:11434/v1`, no key). On Windows PowerShell,
use `$env:LLM_MODEL="..."` instead of `export`.

Check the connection:

    python llm.py

Run the minimal agent on Lab 1's data, and the harness on Lab 3's notice:

    cd ../lab1_agent_loop && python ../build_your_own/agent_min.py
    cd ../build_your_own && python example.py

After `example.py`, run `python ../checks/lab3.py` and read
`../lab3_prompt_injection/trace.json`: every thought, tool call and observation from the run.

Smaller and cheaper models fail in instructive ways here: wrong arithmetic, invented file
names, loops that never finish. Watch which harness feature catches each one.
