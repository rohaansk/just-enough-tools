---
description: Pick the fewest tools (MCP servers, plugins, APIs) needed for a task or for this project
argument-hint: [task description, or leave empty to scan this project]
---

Follow the `agent-tool-picker` skill.

- If "$ARGUMENTS" is non-empty, run `python3 scripts/toolpick.py task "$ARGUMENTS"` from the just-enough-tools repo root (or the TOOLPICK_HOME path the skill uses).
- If it is empty, run `python3 scripts/toolpick.py scan <current project root>`.

Summarize the verdicts in a few lines: what needs no tool, what's worth adding and why, and the config block for anything worth adding. Do not change any MCP config unless I say yes.
