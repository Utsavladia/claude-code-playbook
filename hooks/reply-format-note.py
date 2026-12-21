#!/usr/bin/env python3
"""Reply format note: keeps Claude's replies short.

Two modes, one file:
  (no argument)  Stop hook. Measures the reply just sent. If it is too long,
                 too wide, or has a "diagram" of only words and arrows, it saves
                 a one-line note for this session.
  --show         UserPromptSubmit hook. Prints the saved note (once) so Claude
                 sees it at the start of the next turn.

Never blocks, never errors (always exit 0).
Limits: env REPLY_MAX_LINES (default 10) and REPLY_MAX_WIDTH (default 60).
"""
import json, os, re, sys

MAX_LINES = int(os.environ.get("REPLY_MAX_LINES", "10"))
MAX_WIDTH = int(os.environ.get("REPLY_MAX_WIDTH", "60"))
LINE_SLACK, WIDTH_SLACK = 2, 10  # near misses stay quiet
STATE = os.path.expanduser("~/.claude/state")
HEADER = re.compile(r"^\s*(#{1,4}\s+\S.{0,40}|\*\*[^*]{1,40}\*\*)\s*$")
VISUAL = re.compile(r"[┌┐└┘├┤┬┴│█░●]")  # boxes, trees, bars, timelines
ARROW = re.compile(r"[→▼↓⟶▶]")
PLAIN = re.compile(r"^```\s*(text)?\s*$")  # untagged blocks are diagrams; ```bash etc. are code


def measure(text):
    lines, wide, widest, code = 0, 0, 0, False
    for raw in text.splitlines():
        s = raw.rstrip()
        if s.strip().startswith(("```", "~~~")):
            code = not code
            continue
        if not s.strip() or (not code and HEADER.match(s)):
            continue
        if "http://" in s or "https://" in s:
            continue  # a link can't be split
        if not code:
            lines += 1
        if len(s) > MAX_WIDTH + WIDTH_SLACK:
            wide += 1
            widest = max(widest, len(s))
    return lines, wide, widest


def bare_diagrams(text):
    """Untagged code blocks drawn only with words and arrows: no boxes, tree, bars or timeline."""
    n, opening, blk = 0, None, []
    for s in text.splitlines():
        if s.strip().startswith("```"):
            if opening is None:
                opening, blk = s.strip(), []
            else:
                body = "\n".join(blk)
                if PLAIN.match(opening) and ARROW.search(body) and not VISUAL.search(body):
                    n += 1
                opening = None
        elif opening is not None:
            blk.append(s)
    return n


def note_path(session_id):
    safe = re.sub(r"[^A-Za-z0-9_-]", "", session_id or "default") or "default"
    return os.path.join(STATE, f"reply-format-note-{safe}.txt")


def stop_mode():
    raw = sys.stdin.read()
    data = json.loads(raw) if raw.strip() else {}
    text = data.get("last_assistant_message") or ""
    if data.get("stop_hook_active") or not text.strip():
        return
    lines, wide, widest = measure(text)
    over = []
    if lines > MAX_LINES + LINE_SLACK:
        over.append(f"{lines} lines (aim {MAX_LINES})")
    if wide:
        over.append(f"{wide} lines wider than {MAX_WIDTH} characters (widest {widest})")
    bare = bare_diagrams(text)
    if bare:
        over.append(f"{bare} diagram(s) of only words and arrows (draw boxes, a tree, bars or a timeline)")
    if not over:
        return
    os.makedirs(STATE, exist_ok=True)
    with open(note_path(data.get("session_id")), "w") as f:
        f.write(
            "[FORMAT NOTE] Your last reply had " + "; ".join(over) + f". Next reply: about {MAX_LINES} lines, "
            f"each under {MAX_WIDTH} characters: split long bullets, cut extra sections; diagrams as real visuals. "
            "If the user asked for detail, ignore the length."
        )


def show_mode():
    raw = sys.stdin.read()
    data = json.loads(raw) if raw.strip() else {}
    path = note_path(data.get("session_id"))
    if os.path.exists(path):
        print(open(path).read())
        os.remove(path)  # show once


if __name__ == "__main__":
    try:
        show_mode() if "--show" in sys.argv else stop_mode()
    except Exception:
        pass
    sys.exit(0)
