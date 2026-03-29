# plain-english-claude

A tool that automatically translates every bash command into plain English — shown as a banner before the permission dialog — so you always know exactly what Claude is doing, without needing to understand code.

Unlike an approach that asks Claude to remember to explain things, this works by calling the Anthropic API directly from a hook. The translation is guaranteed for every command, independent of Claude's behavior.

**Example — instead of just seeing:**
```
rm -rf temp/
```

**You see this banner first:**
> `PreToolUseBash hook says: Delete the temp folder and all its contents permanently.`

Then the normal permission dialog appears.

---

## How it works

Three layers work together:

| Layer | What it is | What it does |
|-------|-----------|--------------|
| `hooks/PreToolUseBash` | Fires before every terminal command | Calls the Anthropic API, gets a one-sentence translation, shows it as a banner |
| `CLAUDE.md` | Loaded into every Claude session | Instructs Claude to explain file edits and tool use in chat |
| `hooks/UserPromptSubmit` | Fires on every message | Reinforces the file/tool explanation rule |

The banner from `PreToolUseBash` appears in Claude Code's UI as `"PreToolUseBash hook says: ..."` — this is a `systemMessage` field, which is guaranteed to be shown before the permission dialog regardless of what Claude does in chat.

---

## Installation

### Easy setup

Don't want to run any commands yourself? Just open Claude Code and paste this:

> "Please install plain-english-claude from this repo for me: https://github.com/richling98/plain-english-claude"

Claude will clone the repo, copy all the files into the right places, set up your API key, and confirm when it's done.

### Step 1 — Copy CLAUDE.md

```bash
cp CLAUDE.md ~/.claude/CLAUDE.md
```

This puts the plain-English explanation rules directly into Claude's memory for every session.

> If you already have a `~/.claude/CLAUDE.md`, append the contents of this file to it rather than replacing it.

### Step 2 — Copy the hooks

```bash
cp hooks/PreToolUseBash ~/.claude/hooks/PreToolUseBash
cp hooks/UserPromptSubmit ~/.claude/hooks/UserPromptSubmit
cp hooks/explain_command.py ~/.claude/hooks/explain_command.py
chmod +x ~/.claude/hooks/PreToolUseBash
chmod +x ~/.claude/hooks/UserPromptSubmit
chmod +x ~/.claude/hooks/explain_command.py
```

### Step 3 — Set your Anthropic API key

The hook calls the Anthropic API to generate translations. Add this to your shell profile (`~/.zshrc` or `~/.bashrc`):

```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

Then reload your shell:

```bash
source ~/.zshrc  # or source ~/.bashrc
```

> **Cost:** Each translation uses `claude-haiku-4-5` with a maximum of 80 output tokens — roughly $0.00025 per command. For typical usage (dozens of commands per session), this adds up to fractions of a cent per day.

> **No API key?** The hook fails gracefully — if `ANTHROPIC_API_KEY` is not set, no banner appears and commands proceed normally through the standard permission dialog.

### Step 4 — Update your Claude settings

Open `~/.claude/settings.json` in a text editor. If the file is empty or just contains `{}`, replace it entirely with the contents of `settings-snippet.json` from this repo.

If you already have other settings in your `settings.json`, carefully merge the `hooks` section from `settings-snippet.json` into your existing file.

### Step 5 — Restart Claude Code

Close and reopen Claude Code (or start a new session) for the changes to take effect.

---

## Testing

Verify the hook outputs valid JSON:

```bash
echo '{"tool_input": {"command": "npm install"}}' | ~/.claude/hooks/PreToolUseBash | python3 -m json.tool
```

Check latency (should be under 1 second):

```bash
time echo '{"tool_input": {"command": "ls -la"}}' | ~/.claude/hooks/PreToolUseBash
```

Test graceful fallback when API key is missing:

```bash
ANTHROPIC_API_KEY="" echo '{"tool_input": {"command": "rm -rf ."}}' | ~/.claude/hooks/PreToolUseBash
```

---

## Customization

- **To disable:** Delete or rename `~/.claude/hooks/PreToolUseBash` and `~/.claude/CLAUDE.md`.
- **To change the model:** Edit `~/.claude/hooks/explain_command.py` and change `MODEL = "claude-haiku-4-5"` to a different model.
- **To re-enable confirmation prompts:** Edit `~/.claude/CLAUDE.md` and change the rule to ask "Shall I proceed?" instead of proceeding immediately.

---

## Files

```
plain-english-claude/
├── CLAUDE.md                          # Plain-English rules — loaded into every Claude session
├── hooks/
│   ├── PreToolUseBash                 # Bash wrapper: extracts command, calls explain_command.py
│   ├── UserPromptSubmit               # Fires on every message: reinforces file/tool explanation
│   └── explain_command.py             # Calls Anthropic API, outputs systemMessage banner
└── settings-snippet.json              # The settings.json changes needed
```
