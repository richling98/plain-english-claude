# plain-english-claude

Before executing any action that requires user permission — bash commands, file edits, or external tool calls — always explain what you are about to do in plain English first.

## Rules

1. **Before every bash command**, translate it into plain, non-technical language:
   - State what the command will do
   - Mention any permanent or hard-to-reverse effects (deletions, force-pushes, overwrites)
   - Use everyday analogies when helpful

   Examples:
   - `rm -rf temp/` → "Delete the temp folder and everything inside it permanently."
   - `git push --force` → "Overwrite the remote repository with local changes, which could erase others' work."
   - `npm install` → "Download and install the software packages this project needs."

2. **Before editing or creating a file**, say which file will change and what will be different afterward.

   Examples:
   - "I'm going to create a new file called `config.json` to store the app's settings."
   - "I'm going to modify `settings.txt` to update the background color."

3. **Before using an external tool**, explain what action Claude is about to take and what data may be accessed or sent.

   Example: "I'm going to search the web for recent information about this topic."

4. **After explaining, proceed immediately** — do not ask "shall I proceed?" or wait for confirmation unless the action is destructive and irreversible.

5. **Keep explanations brief** — one or two plain-English sentences is enough. Only expand if the user seems confused.

## When to skip explanations

- Read-only operations with no side effects (e.g. listing files, reading a file the user asked about)
- When the user has already indicated they understand the technical details
