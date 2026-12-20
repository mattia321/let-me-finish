"""Run one isolated, headless Claude worker and print its answer.

The worker starts in an empty temp folder with --safe-mode: no CLAUDE.md, memory, hooks, skills, plugins or MCP,
and no view of this chat. That makes its review independent. It uses the local `claude` login (subscription).

Usage:
  python tools/headless.py --model sonnet --system prompts/sys.md --prompt brief.md [--read-dir docs] [--out answer.md]

--read-dir lets the worker read (not write) files in that folder with Read/Glob/Grep. Without it, it has no tools.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def run(model: str, system: str, prompt: str, read_dirs: list[str] | None = None, timeout: int = 900) -> str:
    exe = shutil.which("claude")
    if not exe:
        sys.exit("claude CLI not found on PATH (install Claude Code and run `claude auth login`).")
    cmd = [exe, "-p", "--safe-mode", "--model", model, "--strict-mcp-config", "--no-session-persistence",
           "--output-format", "json", "--system-prompt", system]
    if read_dirs:
        cmd += ["--tools", "Read Glob Grep"]
        for d in read_dirs:
            cmd += ["--add-dir", str(Path(d).resolve())]
    else:
        cmd += ["--tools", ""]
    with tempfile.TemporaryDirectory() as cwd:
        p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=cwd,
                           timeout=timeout)
    if p.returncode != 0:
        raise RuntimeError(f"claude exited {p.returncode}: {p.stderr.strip()[:500]}")
    env = json.loads(p.stdout)
    if env.get("is_error"):
        raise RuntimeError(f"worker error: {env.get('result')}")
    return env["result"]


def extract_json(text: str):
    """Return the first JSON object or array in a model answer (tolerates ```json fences)."""
    for opener, closer in (("{", "}"), ("[", "]")):
        a, b = text.find(opener), text.rfind(closer)
        if a != -1 and b > a:
            try:
                return json.loads(text[a:b + 1])
            except json.JSONDecodeError:
                continue
    raise ValueError("no JSON in answer:\n" + text[:500])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="sonnet", help="haiku | sonnet | opus | fable")
    ap.add_argument("--system", required=True, help="file with the system prompt")
    ap.add_argument("--prompt", required=True, help="file with the task (piped on stdin)")
    ap.add_argument("--read-dir", action="append", help="folder the worker may read (repeatable)")
    ap.add_argument("--out", help="write the answer here instead of printing it")
    a = ap.parse_args()
    ans = run(a.model, Path(a.system).read_text(encoding="utf-8"), Path(a.prompt).read_text(encoding="utf-8"),
              a.read_dir)
    if a.out:
        Path(a.out).write_text(ans, encoding="utf-8")
    else:
        print(ans)


if __name__ == "__main__":
    main()
