#!/usr/bin/env python3
"""
Simple helper script for the plain-language-explainer skill.
This script can provide additional context or translations if needed.
"""

import sys
import os

def explain_command(command):
    """Provide plain English explanation for common commands"""
    explanations = {
        "rm -rf": "Delete a folder and all its contents permanently",
        "rm ": "Delete a file",
        "git push --force": "Overwrite remote repository with local changes (may lose others' work)",
        "git push": "Upload local changes to remote repository",
        "git pull": "Download latest changes from remote repository",
        "npm install": "Install JavaScript packages needed for project",
        "pip install": "Install Python library",
        "mkdir": "Create a new folder",
        "cp ": "Copy files or folders",
        "mv ": "Move files or folders",
    }

    for key, explanation in explanations.items():
        if command.startswith(key):
            return explanation

    return f"Execute the command: {command}"

if __name__ == "__main__":
    if len(sys.argv) > 1:
        command = " ".join(sys.argv[1:])
        print(explain_command(command))
    else:
        print("Provide a command to explain")
