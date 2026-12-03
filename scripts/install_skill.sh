#!/usr/bin/env sh
# Install the agent-tool-picker skill for Claude Code (user scope) so it works in every project.
# Usage: sh scripts/install_skill.sh            (installs to ~/.claude/skills/agent-tool-picker)
set -eu
HERE=$(cd "$(dirname "$0")/.." && pwd)
DEST="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}/agent-tool-picker"
mkdir -p "$DEST"
# point the skill at this clone (paths with | are not supported)
sed "s|TOOLPICK_HOME|$HERE|g" "$HERE/.claude/skills/agent-tool-picker/SKILL.md" > "$DEST/SKILL.md"
echo "Just Enough Tools: installed the agent-tool-picker skill to $DEST (catalog at $HERE)."
echo "In any project, ask Claude Code: \"what tools do I need for this project?\""
