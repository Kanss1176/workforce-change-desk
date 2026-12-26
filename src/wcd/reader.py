"""Use a local AI model to turn a message into a change request."""
import json
import re
import urllib.request

from wcd.config import AI_ENABLED

MODEL = "qwen2.5:3b"
PROMPT = """Read the message about a reporting line change.
Reply only with JSON: {"post": "...", "new_manager": "..."}
"post" is the post that moves. "new_manager" is the post it will report to.
If the message does not clearly ask for one change, use null for both.
Message: """


def ask_ollama(message):
    body = {"model": MODEL, "prompt": PROMPT + message, "stream": False,
            "format": "json", "options": {"temperature": 0}}
    request = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=300) as response:
        return json.loads(response.read())["response"]


def read_request(message, known_posts, ask=ask_ollama, enabled=AI_ENABLED):
    """Return a checked request, or None so that a person handles it."""
    if not enabled:
        return None
    mentioned = [p for p in known_posts
                 if re.search(rf"(?<!\w){re.escape(p)}(?!\w)", message)]
    if len(mentioned) > 2:
        return None
    try:
        answer = json.loads(ask(message))
        post, manager = answer["post"], answer["new_manager"]
    except (OSError, ValueError, KeyError, TypeError):
        return None
    for value in (post, manager):
        if not isinstance(value, str) or value not in known_posts:
            return None
        if not re.search(rf"(?<!\w){re.escape(value)}(?!\w)", message):
            return None
    if post == manager:
        return None
    return {"post": post, "new_manager": manager}