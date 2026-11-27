#!/usr/bin/env python3
"""
Hook PostToolUse, sur Edit|Write.
Quand un AGENTS.md est créé ou modifié, garantit qu'un CLAUDE.md existe au
même niveau, avec pour seul contenu `@AGENTS.md` : le pont que Claude Code
lit nativement, AGENTS.md restant la source de vérité unique.

Idempotent :
- CLAUDE.md déjà présent et correct (@AGENTS.md) → silencieux
- CLAUDE.md présent avec un autre contenu → warning, n'écrase pas
- Absent → créé
"""
import sys
import json
import os

BRIDGE = "@AGENTS.md\n"

try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)

file_path = data.get('tool_input', {}).get('file_path', '')

if os.path.basename(file_path) != "AGENTS.md":
    sys.exit(0)

claude_path = os.path.join(os.path.dirname(file_path), "CLAUDE.md")

try:
    if os.path.exists(claude_path):
        with open(claude_path, "r", encoding="utf-8") as f:
            content = f.read()
        if content.strip() == "@AGENTS.md":
            sys.exit(0)
        print(
            f"⚠ {claude_path} existe déjà avec un autre contenu. Non modifié.",
            file=sys.stderr
        )
        sys.exit(0)

    with open(claude_path, "w", encoding="utf-8") as f:
        f.write(BRIDGE)
    print(f"✓ CLAUDE.md créé à côté de {file_path}", file=sys.stderr)
except Exception as e:
    print(f"ensure_claude_bridge: {e}", file=sys.stderr)
