# plain-english-claude

A tool that makes Claude explain every command, file edit, and tool use in plain English before acting — so you always know what Claude is doing and why, without needing to understand code. As Claude becomes increasingly used by non-technical developers, it is important to know what Claude is doing, instead of simply blindly accepting every single Bash command. By using plain-english-claude, you will actually understand what Claude is doing under the hood.

## What it does

Whenever Claude is about to run a command, edit a file, or use a tool, it first explains what it's about to do in everyday language — like having a translator sitting next to you while Claude works.

**Example — instead of just running:**
```
rm -rf temp/
```

**Claude will say:**
> "I'm going to delete the temp folder and everything inside it permanently."

Then proceed.

---

## Installation

### Easy setup

Don't want to run any commands yourself? Just open Claude Code and paste this:

> "Please install plain-english-claude from this repo for me: https://github.com/richling98/plain-english-claude"

Claude will clone the repo, copy all the files into the right places, update your settings, and confirm when it's done.

### Step 1 — Copy CLAUDE.md

```bash
cp CLAUDE.md ~/.claude/CLAUDE.md
```

This is the most important file. It puts the plain-English explanation rules directly into Claude's memory for every session — no skill invocation needed.

> If you already have a `~/.claude/CLAUDE.md`, append the contents of this file to it rather than replacing it.

### Step 2 — Copy the hooks

```bash
cp hooks/UserPromptSubmit ~/.claude/hooks/UserPromptSubmit
cp hooks/PreToolUseBash ~/.claude/hooks/PreToolUseBash
chmod +x ~/.claude/hooks/UserPromptSubmit
chmod +x ~/.claude/hooks/PreToolUseBash
```

This installs two small scripts that reinforce the explanation rules before every message and every terminal command.

### Step 3 — Update your Claude settings

Open `~/.claude/settings.json` in a text editor. If the file is empty or just contains `{}`, replace it entirely with the contents of `settings-snippet.json` from this repo.

If you already have other settings in your `settings.json`, carefully merge the `hooks` section from `settings-snippet.json` into your existing file.

### Step 4 — Restart Claude Code

Close and reopen Claude Code (or start a new session) for the changes to take effect.

---

## How it works

The behavior is guaranteed by three layers:

| Layer | What it is | What it does |
|-------|-----------|--------------|
| `CLAUDE.md` | Persistent instructions | Loaded into Claude's context every session — Claude always knows the explanation rules without being told |
| `UserPromptSubmit` hook | Fires on every message | Reinforces the rule before Claude starts responding |
| `PreToolUse (Bash)` hook | Fires before every terminal command | Injects the specific command and requires a plain-English translation |

The key improvement over a skill-based approach: **nothing needs to be "called"**. `CLAUDE.md` instructions are always active, so Claude cannot forget or skip them the way it could forget to invoke a skill.

---

## Customization

- **To re-enable confirmation prompts:** Edit `CLAUDE.md` and change the rule to ask "Shall I proceed?" instead of proceeding immediately.
- **To disable:** Delete or rename `~/.claude/CLAUDE.md` (the rules), and optionally remove the hooks.

---

## Files

```
plain-english-claude/
├── CLAUDE.md                                 # Plain-English rules — loaded into every Claude session
├── hooks/
│   ├── UserPromptSubmit                      # Fires on every message you send
│   └── PreToolUseBash                        # Fires before every terminal command
└── settings-snippet.json                     # The settings.json changes needed
```
