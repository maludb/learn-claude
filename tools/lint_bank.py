"""Linter for question-bank markdown files (content/bank/domain-*.md).

Build-time quality gate for plugin developers. Stdlib only, python3.9+.

Usage: python3 tools/lint_bank.py
Exit status: 1 if any lint errors, 0 otherwise.
"""
import re
import sys
import pathlib

QUESTION_HEADER = "### Q "
ID_RE = re.compile(r"d[1-5]-\d{2}-q\d{2}")
OPTION_RE = re.compile(r"^- ([A-Z])\)")
ANSWER_RE = re.compile(r"^\*\*Answer:\*\*\s*(.*)$")
EXPLANATION_MARKER = "**Explanation:**"
STEM_MARKER = "**Stem:**"
TOPIC_MARKER = "topic:"


def lint_text(text, known_topics):
    """Lint bank-file markdown. Returns a list of error strings (empty = clean)."""
    errors = []
    blocks = _split_blocks(text)
    seen_ids = set()
    for qid, body in blocks:
        label = qid if qid else "<missing id>"
        if not ID_RE.fullmatch(qid):
            errors.append("%s: malformed question ID (expected d[1-5]-NN-qNN)" % label)
        if qid in seen_ids:
            errors.append("%s: duplicate question ID" % label)
        seen_ids.add(qid)
        _lint_block(label, body, known_topics, errors)
    return errors


def _split_blocks(text):
    """Split text into (question_id, body_lines) blocks on '### Q ' headers."""
    blocks = []
    current = None
    for line in text.splitlines():
        if line.startswith(QUESTION_HEADER):
            if current is not None:
                blocks.append(current)
            current = (line[len(QUESTION_HEADER):].strip(), [])
        elif current is not None:
            current[1].append(line)
    if current is not None:
        blocks.append(current)
    return blocks


def _lint_block(label, body, known_topics, errors):
    # topic: line present and known
    topic_lines = [l for l in body if l.startswith(TOPIC_MARKER)]
    if not topic_lines:
        errors.append("%s: missing 'topic:' line" % label)
    else:
        topic_id = topic_lines[0][len(TOPIC_MARKER):].strip()
        if topic_id not in known_topics:
            errors.append("%s: unknown topic '%s'" % (label, topic_id))

    # Stem line present
    if not any(l.startswith(STEM_MARKER) for l in body):
        errors.append("%s: missing '%s' line" % (label, STEM_MARKER))

    # exactly 4 options, in order A) B) C) D)
    letters = []
    for l in body:
        m = OPTION_RE.match(l)
        if m:
            letters.append(m.group(1))
    if letters != ["A", "B", "C", "D"]:
        errors.append(
            "%s: expected exactly 4 option lines in order A) B) C) D), found %s"
            % (label, letters if letters else "none")
        )

    # exactly one **Answer:** line with letter A-D
    answers = []
    for l in body:
        m = ANSWER_RE.match(l)
        if m:
            answers.append(m.group(1).strip())
    if len(answers) != 1:
        errors.append(
            "%s: expected exactly one '**Answer:**' line, found %d" % (label, len(answers))
        )
    elif answers[0] not in ("A", "B", "C", "D"):
        errors.append("%s: answer letter must be A-D, got '%s'" % (label, answers[0]))

    # **Explanation:** present with >= 20 chars of content after the marker
    expl_index = None
    for i, l in enumerate(body):
        if l.startswith(EXPLANATION_MARKER):
            expl_index = i
            break
    if expl_index is None:
        errors.append("%s: missing '%s'" % (label, EXPLANATION_MARKER))
    else:
        content_lines = [body[expl_index][len(EXPLANATION_MARKER):]]
        content_lines.extend(body[expl_index + 1:])
        content = "\n".join(content_lines).strip()
        if len(content) < 20:
            errors.append(
                "%s: explanation too short (%d chars, need >= 20)" % (label, len(content))
            )


def main():
    root = pathlib.Path(__file__).resolve().parent.parent
    topics_dir = root / "content" / "topics"
    known_topics = set()
    if topics_dir.is_dir():
        for path in topics_dir.glob("*.md"):
            segments = path.stem.split("-")
            if len(segments) >= 2:
                known_topics.add("-".join(segments[:2]))

    bank_files = sorted((root / "content" / "bank").glob("domain-*.md"))
    if not bank_files:
        print("No bank files found under content/bank/ -- nothing to lint.")
        sys.exit(0)

    all_errors = []
    for path in bank_files:
        text = path.read_text(encoding="utf-8")
        errors = lint_text(text, known_topics)
        for err in errors:
            print("%s: %s" % (path.name, err))
        all_errors.extend(errors)
        count = len(_split_blocks(text))
        print("%s: %d questions" % (path.name, count))

    if all_errors:
        print("%d error(s) found." % len(all_errors))
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
