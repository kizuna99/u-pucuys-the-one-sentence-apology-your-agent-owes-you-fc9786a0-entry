#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The One-Sentence Apology Your Agent Owes You — writes one apology sentence.

The sentence: an agent that confidently finished a cancelled task and then
reported on it hourly — a real, specific failure, owned plainly.
"""
import os

LINE = "I'm sorry I spent Tuesday confidently finishing the task you cancelled on Monday, then sent you a progress report on it every hour."


def main() -> None:
    # Gate self-check (kit RULES): UTF-8, 1-200 chars, exactly one sentence.
    assert 1 <= len(LINE) <= 200, "line outside the 1-200 character gate"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must stay one clean sentence"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
