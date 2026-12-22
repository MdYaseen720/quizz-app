"""Optional: a small AI model that runs on your own laptop (Ollama).

Setup (once):
  1. Install Ollama from https://ollama.com
  2. In a terminal run:  ollama pull qwen2.5:0.5b
  3. Keep Ollama running while you use the program.
If Ollama is not running, the program still works: it uses a plain fallback.
"""
import requests

URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:0.5b"


def ask_ai(prompt):
    """Ask the local model. Return its text, or None if it is not available."""
    try:
        r = requests.post(URL, json={"model": MODEL, "prompt": prompt, "stream": False},
                          timeout=60)
        if r.status_code != 200:
            print("Ollama said:", r.status_code, "- did you run: ollama pull", MODEL)
            return None
        return r.json()["response"].strip()
    except (requests.exceptions.RequestException, KeyError, ValueError):
        print("Ollama is not running, so the plain fallback is used.")
        return None


def fallback_explain(correct):
    """No AI: a plain sentence."""
    return "The correct answer is " + correct + "."


def explain(question, correct):
    """Return (explanation, used_ai). Always returns something usable."""
    answer = ask_ai("In one short sentence, explain why '" + correct +
                    "' is the correct answer to this question: " + question)
    if answer:
        return answer.splitlines()[0][:200], True
    return fallback_explain(correct), False