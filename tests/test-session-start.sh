#!/bin/bash
set -e
SCRIPT="$(dirname "$0")/../scripts/session-start.sh"
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT

# 1. unset data dir -> silent success
OUT=$(CLAUDE_PLUGIN_DATA= bash "$SCRIPT"); [ -z "$OUT" ] || { echo "FAIL: expected silence when CLAUDE_PLUGIN_DATA unset"; exit 1; }

# 2. first run of the day -> emits additionalContext JSON and stamps date
OUT=$(CLAUDE_PLUGIN_DATA="$TMP" bash "$SCRIPT")
echo "$OUT" | jq -e '.hookSpecificOutput.additionalContext' >/dev/null || { echo "FAIL: no additionalContext"; exit 1; }
[ "$(cat "$TMP/last-greeted")" = "$(date +%F)" ] || { echo "FAIL: date not stamped"; exit 1; }

# 3. second run same day -> silent
OUT=$(CLAUDE_PLUGIN_DATA="$TMP" bash "$SCRIPT"); [ -z "$OUT" ] || { echo "FAIL: expected silence on second run"; exit 1; }

# 4. with progress.md present -> greeting includes a personalized line
rm "$TMP/last-greeted"; printf '## Summary\nTotal answered: 42 | Overall: 71%%\n' > "$TMP/progress.md"
OUT=$(CLAUDE_PLUGIN_DATA="$TMP" bash "$SCRIPT")
echo "$OUT" | grep -q "42" || { echo "FAIL: no personalization"; exit 1; }
echo "PASS"
