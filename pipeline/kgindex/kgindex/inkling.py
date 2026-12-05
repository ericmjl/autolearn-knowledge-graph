"""Minimal client for the local Inkling server (SGLang, OpenAI-compatible). Structured JSON output."""
import json
import re
import time
import urllib.request

URL = "http://localhost:8101/v1/chat/completions"


def chat_json(prompt, schema, max_tokens=3000, retries=1, timeout=180, reasoning_effort=None):
    body = {"model": "inkling-2-mini", "messages": [{"role": "user", "content": prompt}],
            "temperature": 0, "max_tokens": max_tokens,
            "response_format": {"type": "json_schema", "json_schema": {"name": "out", "schema": schema}}}
    if reasoning_effort:
        # Without this, hard pairs can spend the whole token budget reasoning and return no JSON.
        body["reasoning_effort"] = reasoning_effort
    last = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(URL, json.dumps(body).encode(), {"Content-Type": "application/json"})
            msg = json.load(urllib.request.urlopen(req, timeout=timeout))["choices"][0]["message"]
            content = msg.get("content") or ""
            m = re.search(r"\{.*\}", content, re.S)
            return json.loads(m.group(0) if m else content)
        except Exception as e:  # network, timeout, or unparsable output
            last = e
            time.sleep(2)
    return {"error": str(last)[:200]}
