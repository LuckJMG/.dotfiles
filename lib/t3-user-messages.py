#!/usr/bin/env python3
"""Export the messages that the user typed in T3 Code, grouped by thread, as text batches.

Each user message comes with the end of the agent reply before it, so that a correction keeps its context.
Usage: t3-user-messages.py OUT_DIR [--since ISO_TIME] [--batch-chars N]
"""
import argparse
import contextlib
import os
import sqlite3
import sys

DB = os.path.expanduser("~/.t3/userdata/statev2.sqlite")
REPLY_TAIL_CHARS = 400

# Skip deleted threads, threads that an agent started, and messages that an agent wrote.
QUERY = """
SELECT m.thread_id, t.title, coalesce(p.title, 'No project'), m.role, m.created_at,
       json_extract(m.payload_json, '$.text')
FROM orchestration_v2_projection_messages m
JOIN orchestration_v2_projection_threads t USING (thread_id)
LEFT JOIN projection_projects p USING (project_id)
WHERE t.deleted_at IS NULL
  AND m.streaming = 0
  AND json_extract(m.payload_json, '$.text') IS NOT NULL
  AND coalesce(json_extract(t.payload_json, '$.lineage.relationshipToParent'), '') <> 'subagent'
  AND json_type(t.payload_json, '$.delegatedFrom') IS NOT 'object'
  AND (m.role = 'assistant'
       OR (m.role = 'user' AND coalesce(json_extract(m.payload_json, '$.createdBy'), 'user') = 'user'))
  AND m.thread_id IN (
        SELECT thread_id FROM orchestration_v2_projection_messages
        WHERE role = 'user' AND created_at > ?)
ORDER BY m.thread_id, m.created_at
"""


def thread_blocks(rows, since):
    """Yield (created_at of first new user message, text block) for each thread with new user messages."""
    current, lines, reply, first_new = None, [], "", None
    for thread_id, title, project, role, created_at, text in rows:
        if thread_id != current:
            if first_new:
                yield first_new, "\n".join(lines)
            current, lines, reply, first_new = thread_id, [f"=== {project} / {title} ({thread_id})"], "", None
        if role == "assistant":
            reply = text
            continue
        if created_at <= since:
            continue
        first_new = first_new or created_at
        if reply:
            lines.append(f"--- agent (end): ...{reply[-REPLY_TAIL_CHARS:].strip()}")
        lines.append(f"--- user {created_at}:\n{text.strip()}")
        reply = ""
    if first_new:
        yield first_new, "\n".join(lines)


def write_batches(blocks, out_dir, batch_chars):
    """Write blocks into files of about batch_chars each. A thread is never split. Return the file paths."""
    paths, batch = [], []
    for block in blocks:
        if batch and sum(map(len, batch)) + len(block) > batch_chars:
            paths.append(flush(batch, out_dir, len(paths)))
            batch = []
        batch.append(block)
    if batch:
        paths.append(flush(batch, out_dir, len(paths)))
    return paths


def flush(batch, out_dir, index):
    path = os.path.join(out_dir, f"batch-{index + 1:02d}.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n\n".join(batch) + "\n")
    return path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("out_dir")
    parser.add_argument("--since", default="", help="ISO time; export only threads with user messages after it")
    parser.add_argument("--batch-chars", type=int, default=120_000)
    args = parser.parse_args()
    if not os.path.exists(DB):
        sys.exit(f"T3 Code database not found: {DB}")
    os.makedirs(args.out_dir, exist_ok=True)
    with contextlib.closing(sqlite3.connect(f"file:{DB}?mode=ro", uri=True)) as db:
        rows = db.execute(QUERY, (args.since,)).fetchall()
    blocks = sorted(thread_blocks(rows, args.since))
    paths = write_batches([b for _, b in blocks], args.out_dir, args.batch_chars)
    print(f"{len(blocks)} threads, {len(paths)} batches")
    for path in paths:
        print(path)


if __name__ == "__main__":
    main()
