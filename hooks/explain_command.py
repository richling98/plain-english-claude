#!/usr/bin/env python3
"""
Calls the Anthropic API to translate a bash command into one plain-English sentence,
then outputs a Claude Code hook JSON payload.

The translation is emitted as a `systemMessage`, which Claude Code renders as a
visible banner ("PreToolUseBash hook says: ...") immediately before the permission
dialog — independent of anything Claude does in chat.

Gracefully falls back to a minimal payload (no banner) if the API is unavailable.
"""

import json
import os
import sys
import urllib.error
import urllib.request
import socket

SYSTEM_PROMPT = (
    "You are a plain-English translator for bash commands. "
    "When given a bash command, reply with exactly one sentence (under 20 words) "
    "that a non-technical person would understand. State what the command will do. "
    "If the command is destructive or irreversible, start the sentence with 'WARNING:'. "
    "No markdown, no code blocks, no explanation of the translation itself."
)

MODEL = "claude-haiku-4-5"
MAX_TOKENS = 80
API_URL = "https://api.anthropic.com/v1/messages"
TIMEOUT_SECONDS = 4


def fallback_output(note: str = "") -> None:
    context = "Plain-English translation unavailable."
    if note:
        context += f" ({note})"
    payload = {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "additionalContext": context,
        }
    }
    print(json.dumps(payload))


def success_output(translation: str) -> None:
    payload = {
        "systemMessage": translation,
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "additionalContext": f"Plain-English translation of this command: {translation}",
        },
    }
    print(json.dumps(payload))


def translate(command: str) -> None:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print(
            "plain-english-claude: ANTHROPIC_API_KEY not set; skipping translation",
            file=sys.stderr,
        )
        fallback_output("API key not configured")
        return

    # Truncate very long commands to avoid excessive token use
    cmd_for_api = command[:500] + (" ... [truncated]" if len(command) > 500 else "")

    body = json.dumps(
        {
            "model": MODEL,
            "max_tokens": MAX_TOKENS,
            "system": SYSTEM_PROMPT,
            "messages": [{"role": "user", "content": cmd_for_api}],
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        API_URL,
        data=body,
        headers={
            "Content-Type": "application/json",
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
            response_body = json.loads(resp.read().decode("utf-8"))
            translation = response_body["content"][0]["text"].strip()
            if not translation:
                fallback_output("empty response")
                return
            success_output(translation)
    except socket.timeout:
        print("plain-english-claude: API timeout", file=sys.stderr)
        fallback_output("API timeout")
    except urllib.error.HTTPError as e:
        print(f"plain-english-claude: API HTTP error {e.code}", file=sys.stderr)
        fallback_output(f"API error {e.code}")
    except urllib.error.URLError as e:
        print(f"plain-english-claude: network error: {e.reason}", file=sys.stderr)
        fallback_output("network error")
    except (KeyError, IndexError, json.JSONDecodeError) as e:
        print(f"plain-english-claude: unexpected API response: {e}", file=sys.stderr)
        fallback_output("unexpected response")


def main() -> None:
    command = sys.argv[1] if len(sys.argv) > 1 else ""
    command = command.strip()

    if not command:
        fallback_output("empty command")
        return

    translate(command)


if __name__ == "__main__":
    main()
