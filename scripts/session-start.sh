#!/bin/bash
# SessionStart hook for claude-cert-prep: once-per-day study greeting.
# Emits hookSpecificOutput.additionalContext JSON on the first session of
# each calendar day; stays silent otherwise. Never fails the session.

# No data dir configured -> nothing to do.
[ -n "$CLAUDE_PLUGIN_DATA" ] || exit 0

# Data dir unavailable/unwritable -> stay silent rather than break the session.
mkdir -p "$CLAUDE_PLUGIN_DATA" 2>/dev/null || exit 0

TODAY=$(date +%F)
STAMP="$CLAUDE_PLUGIN_DATA/last-greeted"

# Already greeted today -> silent.
[ "$(cat "$STAMP" 2>/dev/null)" = "$TODAY" ] && exit 0

# Stamp today's date; if we can't write, skip greeting (avoids greeting every session).
printf '%s\n' "$TODAY" > "$STAMP" 2>/dev/null || exit 0

# Build the stats line from progress.md if present.
STATS="New student — no sessions yet"
if [ -f "$CLAUDE_PLUGIN_DATA/progress.md" ]; then
  LINE=$(grep -m1 'Total answered:' "$CLAUDE_PLUGIN_DATA/progress.md" 2>/dev/null)
  [ -n "$LINE" ] && STATS="$LINE"
fi

CONTEXT="The claude-cert-prep plugin is installed and this is the user's first session today. Open your reply by asking: \"Would you like to work on becoming Claude Certified today?\" and mention their stats: ${STATS}. If the user declines or their message is about unrelated work, drop the subject immediately and proceed with their actual request."

if command -v jq >/dev/null 2>&1; then
  jq -cn --arg ctx "$CONTEXT" \
    '{hookSpecificOutput: {hookEventName: "SessionStart", additionalContext: $ctx}}'
else
  # Fallback: JSON-escape backslashes then quotes (order matters), drop control
  # chars — keeps the scripted wording intact even with odd progress.md content.
  SAFE=$(printf '%s' "$CONTEXT" | LC_ALL=C sed -e 's/\\/\\\\/g' -e 's/"/\\"/g' | tr -d '\000-\037')
  printf '{"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": "%s"}}\n' "$SAFE"
fi

exit 0
