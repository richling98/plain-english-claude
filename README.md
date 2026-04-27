# plain-english-claude

A Claude Code skill that translates technical commands into plain English before executing them — so you always know what Claude is doing and why, without needing to understand code. As Claude becomes increasingly used by non-technical developers, it is important to know what Claude is doing, instead of simply blindly accepting every single Bash command. By using plain-english-claude, you will actually understand what Claude is doing under the hood. 

## Static site

A one-page static overview lives in `site/`. Preview it locally with:

```bash
python3 -m http.server 8000 --directory site
```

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

> "Please install the plain-english-claude skill from this repo for me: https://github.com/richling98/plain-english-claude"

Claude will clone the repo, copy all the files into the right places, update your settings, and confirm when it's done.

### Step 1 — Copy the skill

```bash
cp -r skills/plain-language-explainer ~/.claude/skills/
```

This copies the skill into Claude's skills folder so Claude knows it exists.

### Step 2 — Copy the hooks

```bash
cp hooks/UserPromptSubmit ~/.claude/hooks/UserPromptSubmit
cp hooks/PreToolUseBash ~/.claude/hooks/PreToolUseBash
chmod +x ~/.claude/hooks/UserPromptSubmit
chmod +x ~/.claude/hooks/PreToolUseBash
```

This installs two small scripts that automatically remind Claude to explain things before acting.

### Step 3 — Update your Claude settings

Open `~/.claude/settings.json` in a text editor. If the file is empty or just contains `{}`, replace it entirely with the contents of `settings-snippet.json` from this repo.

If you already have other settings in your `settings.json`, carefully merge the `hooks` section from `settings-snippet.json` into your existing file.

### Step 4 — Restart Claude Code

Close and reopen Claude Code (or start a new session) for the changes to take effect.

---

## How it works

Two hooks are installed:

| Hook | When it fires | What it does |
|------|--------------|--------------|
| `UserPromptSubmit` | Every time you send a message | Reminds Claude to check if an explanation is needed |
| `PreToolUse (Bash)` | Every time Claude runs a terminal command | Forces Claude to translate that specific command to plain English first |

---

## Customization

- **To stop asking for confirmation before acting:** This is already the default — Claude explains and proceeds immediately.
- **To re-enable confirmation prompts:** Edit `skills/plain-language-explainer/SKILL.md` and change step 5 back to asking "Shall I proceed?"
- **To disable the skill:** Delete or rename `~/.claude/hooks/UserPromptSubmit` and `~/.claude/hooks/PreToolUseBash`.

---

## Files

```
plain-english-claude/
├── skills/
│   └── plain-language-explainer/
│       ├── SKILL.md                          # The skill instructions Claude follows
│       ├── references/
│       │   └── command-translations.md       # Plain-English translations for common commands
│       └── scripts/
│           └── explainer.py                  # Helper script for command explanations
├── hooks/
│   ├── UserPromptSubmit                      # Fires on every message you send
│   └── PreToolUseBash                        # Fires before every terminal command
└── settings-snippet.json                     # The settings.json changes needed
```
