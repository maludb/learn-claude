"""Tests for tools/lint_bank.py. Plain python3 asserts, no pytest."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
from lint_bank import lint_text

KNOWN_TOPICS = {"d1-01", "d1-02"}

GOOD = """### Q d1-01-q01
topic: d1-01
scenario: Customer Support Resolution Agent
**Stem:** An agent loop keeps running after the model answers. What signals completion?
- A) The assistant text contains the word "done"
- B) stop_reason is "end_turn"
- C) The iteration cap is reached
- D) The last tool result is empty
**Answer:** B
**Explanation:** The loop continues on "tool_use" and terminates on "end_turn"; text-parsing and iteration caps are documented anti-patterns.
"""

# 1. Good block lints clean
errors = lint_text(GOOD, KNOWN_TOPICS)
assert errors == [], "good block should lint clean, got: %r" % errors

# 2. Bad answer letter -> error mentioning "answer"
bad_answer = GOOD.replace("**Answer:** B", "**Answer:** E")
errors = lint_text(bad_answer, KNOWN_TOPICS)
assert errors, "bad answer letter should produce errors"
assert any("answer" in e.lower() for e in errors), \
    "expected an error mentioning 'answer', got: %r" % errors

# 3. Duplicated block -> error mentioning "duplicate"
errors = lint_text(GOOD + "\n" + GOOD, KNOWN_TOPICS)
assert errors, "duplicated block should produce errors"
assert any("duplicate" in e.lower() for e in errors), \
    "expected an error mentioning 'duplicate', got: %r" % errors

# 4. Good block against wrong known_topics -> error mentioning "topic"
errors = lint_text(GOOD, {"d2-01"})
assert errors, "unknown topic should produce errors"
assert any("topic" in e.lower() for e in errors), \
    "expected an error mentioning 'topic', got: %r" % errors

# 5. Missing Stem line -> error
no_stem = "\n".join(
    line for line in GOOD.splitlines() if not line.startswith("**Stem:**")
)
errors = lint_text(no_stem, KNOWN_TOPICS)
assert errors, "missing Stem should produce errors"
assert any("stem" in e.lower() for e in errors), \
    "expected an error mentioning 'stem', got: %r" % errors

# 6. Only 3 options -> error
three_options = "\n".join(
    line for line in GOOD.splitlines() if not line.startswith("- D)")
)
errors = lint_text(three_options, KNOWN_TOPICS)
assert errors, "3 options should produce errors"
assert any("option" in e.lower() for e in errors), \
    "expected an error mentioning 'option', got: %r" % errors

# 7. Explanation shorter than 20 chars -> error
short_expl = "\n".join(
    "**Explanation:** Too short." if line.startswith("**Explanation:**") else line
    for line in GOOD.splitlines()
)
errors = lint_text(short_expl, KNOWN_TOPICS)
assert errors, "short explanation should produce errors"
assert any("explanation" in e.lower() for e in errors), \
    "expected an error mentioning 'explanation', got: %r" % errors

# 8. Malformed ID (d6 is out of the d1-d5 range) -> error
bad_id = GOOD.replace("### Q d1-01-q01", "### Q d6-01-q01")
errors = lint_text(bad_id, KNOWN_TOPICS)
assert errors, "malformed ID should produce errors"
assert any("id" in e.lower() for e in errors), \
    "expected an error mentioning the ID, got: %r" % errors

# 9. Options out of order -> error
swapped = GOOD.replace(
    '- A) The assistant text contains the word "done"\n- B) stop_reason is "end_turn"',
    '- B) stop_reason is "end_turn"\n- A) The assistant text contains the word "done"',
)
errors = lint_text(swapped, KNOWN_TOPICS)
assert errors, "out-of-order options should produce errors"
assert any("option" in e.lower() for e in errors), \
    "expected an error mentioning 'option', got: %r" % errors

# 9b. Trailing extra option E after A-D -> error
trailing_e = GOOD.replace(
    "- D) The last tool result is empty",
    "- D) The last tool result is empty\n- E) A fifth bogus option",
)
errors = lint_text(trailing_e, KNOWN_TOPICS)
assert errors, "5 options (A-E) should produce errors"
assert any("option" in e.lower() for e in errors), \
    "expected an error mentioning 'option', got: %r" % errors

# 9c. Extra option E interleaved before D (A,B,C,E,D) -> error
interleaved_e = GOOD.replace(
    "- D) The last tool result is empty",
    "- E) A bogus option out of nowhere\n- D) The last tool result is empty",
)
errors = lint_text(interleaved_e, KNOWN_TOPICS)
assert errors, "options A,B,C,E,D should produce errors"
assert any("option" in e.lower() for e in errors), \
    "expected an error mentioning 'option', got: %r" % errors

# 10. Two Answer lines -> error (exactly one required)
double_answer = GOOD.replace("**Answer:** B", "**Answer:** B\n**Answer:** C")
errors = lint_text(double_answer, KNOWN_TOPICS)
assert errors, "two Answer lines should produce errors"
assert any("answer" in e.lower() for e in errors), \
    "expected an error mentioning 'answer', got: %r" % errors

# 11. Missing topic line -> error
no_topic = "\n".join(
    line for line in GOOD.splitlines() if not line.startswith("topic:")
)
errors = lint_text(no_topic, KNOWN_TOPICS)
assert errors, "missing topic line should produce errors"
assert any("topic" in e.lower() for e in errors), \
    "expected an error mentioning 'topic', got: %r" % errors

# 12. Error messages include the question ID
errors = lint_text(bad_answer, KNOWN_TOPICS)
assert any("d1-01-q01" in e for e in errors), \
    "errors should include the question ID, got: %r" % errors

# 13. Empty text lints clean
assert lint_text("", KNOWN_TOPICS) == []

print("OK")
