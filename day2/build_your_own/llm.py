"""The smallest possible client for a chat model.

agent_min.py and harness.py talk to a model through `chat()`. It sends a plain HTTP
request to any server that speaks the OpenAI-style chat completions API. Pick one with
three environment variables:

    LLM_BASE_URL   where to send requests
    LLM_MODEL      which model to ask (copy the exact name from the provider's model list)
    LLM_API_KEY    your key

Base URLs that work:

    Google Gemini   https://generativelanguage.googleapis.com/v1beta/openai   (free key at aistudio.google.com)
    OpenRouter      https://openrouter.ai/api/v1                              (some models are free)
    Groq            https://api.groq.com/openai/v1
    OpenAI          https://api.openai.com/v1
    Ollama          http://localhost:11434/v1                                 (a model on your own machine, no key)

Standard library only, so you can read every line of what is happening.
"""
import json
import os
import urllib.error
import urllib.request


def settings():
    missing = [v for v in ("LLM_BASE_URL", "LLM_MODEL") if not os.environ.get(v)]
    if missing:
        raise SystemExit("Set " + " and ".join(missing) + " first. See the top of llm.py "
                         "or build_your_own/README.md for providers and examples.")
    return {
        "base_url": os.environ["LLM_BASE_URL"].rstrip("/"),
        "model": os.environ["LLM_MODEL"],
        "api_key": os.environ.get("LLM_API_KEY", "none"),
    }


def chat(messages, json_mode=False, temperature=None, timeout=300):
    """Send a list of {"role", "content"} messages, return the reply text.

    json_mode=True asks the server to return one JSON object. Not every
    provider enforces it, so callers still check what comes back.
    """
    s = settings()
    body = {"model": s["model"], "messages": messages}
    if json_mode:
        body["response_format"] = {"type": "json_object"}
    if temperature is not None:
        body["temperature"] = temperature
    if ":11434" in s["base_url"]:
        body["reasoning_effort"] = "none"     # Ollama: skip hidden thinking, answer directly
    req = urllib.request.Request(
        s["base_url"] + "/chat/completions",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json",
                 "Authorization": "Bearer " + s["api_key"]},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read())
    except urllib.error.HTTPError as e:
        detail = e.read().decode(errors="replace")[:300]
        raise RuntimeError(f"{s['base_url']} answered HTTP {e.code}: {detail}") from None
    except urllib.error.URLError as e:
        raise RuntimeError(
            f"Could not reach {s['base_url']} ({e.reason}). Check LLM_BASE_URL.") from None
    return data["choices"][0]["message"]["content"] or ""


def parse_json(text):
    """Pull the first JSON object out of a reply, tolerating code fences or chatter."""
    text = text.strip()
    if text.startswith("```"):
        text = text.strip("`")
        text = text[text.find("{"):]
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end == -1:
        raise ValueError("no JSON object in reply")
    return json.loads(text[start:end + 1])


if __name__ == "__main__":
    print(settings())
    print(chat([{"role": "user", "content": "Say hello in five words."}]))
