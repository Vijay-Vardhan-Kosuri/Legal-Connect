"""Developer 1 GitHub & Git PR Automation CLI (Core Platform and Client Experience)."""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "scripts" / "github_config.json"
REGISTRY_PATH = ROOT / "scripts" / "task_registry.json"
STATE_PATH = ROOT / "scripts" / ".dev1_state.json"
DEV_KEY = "developer_1"
TOKEN_ENV = "DEVELOPER_1_GITHUB_TOKEN"


def load_json(path: Path, default=None):
    if not path.exists():
        return default if default is not None else {}
    return json.loads(path.read_text(encoding="utf-8"))


def save_state(state: dict):
    STATE_PATH.write_text(json.dumps(state, indent=2), encoding="utf-8")


def run_cmd(cmd: list[str], env=None, dry_run: bool = False) -> tuple[int, str, str]:
    if dry_run:
        print(f"[DRY-RUN] {' '.join(cmd)}")
        return 0, "", ""
    merged_env = os.environ.copy()
    if env:
        merged_env.update(env)
    proc = subprocess.run(cmd, cwd=str(ROOT), env=merged_env, capture_output=True, text=True)
    return proc.returncode, proc.stdout.strip(), proc.stderr.strip()


def require_token(dry_run: bool) -> str:
    token = os.environ.get(TOKEN_ENV, "").strip()
    if not token and not dry_run:
        raise RuntimeError(f"Environment variable {TOKEN_ENV} is not set. Export your GitHub PAT before running.")
    return token


def get_dev_tasks() -> list[dict]:
    registry = load_json(REGISTRY_PATH, {"tasks": []})
    return [t for t in registry.get("tasks", []) if t.get("owner") == DEV_KEY]


def cmd_status(args):
    state = load_json(STATE_PATH, {"completed": [], "prs": {}})
    tasks = get_dev_tasks()
    code, branch, _ = run_cmd(["git", "rev-parse", "--abbrev-ref", "HEAD"])
    print(f"Developer: {DEV_KEY} | Current Branch: {branch or 'unknown'}")
    print(f"Assigned Tasks: {len(tasks)} | Completed: {len(state['completed'])} | PRs Created: {len(state['prs'])}")
    return 0


def cmd_list_tasks(args):
    state = load_json(STATE_PATH, {"completed": []})
    done = set(state.get("completed", []))
    for t in get_dev_tasks():
        mark = "DONE" if t["id"] in done else "TODO"
        print(f"[{mark}] {t['id']} | branch={t['branch']} | {t['pr_title']}")
    return 0


def cmd_execute_task(args):
    tasks = {t["id"]: t for t in get_dev_tasks()}
    task = tasks.get(args.task_id)
    if not task:
        print(f"Task '{args.task_id}' not found for {DEV_KEY}.", file=sys.stderr)
        return 1

    state = load_json(STATE_PATH, {"completed": [], "prs": {}})
    if task["id"] in state["completed"] and not args.force:
        print(f"Task '{task['id']}' already executed. Duplicate execution prevented.")
        return 0

    cfg = load_json(CONFIG_PATH)
    base_branch = cfg.get("base_branch", "main")

    # Ensure clean base checkout and create feature branch (no develop/static dev branches)
    run_cmd(["git", "checkout", base_branch], dry_run=args.dry_run)
    code, _, err = run_cmd(["git", "checkout", "-b", task["branch"]], dry_run=args.dry_run)
    if code != 0 and not args.dry_run:
        run_cmd(["git", "checkout", task["branch"]], dry_run=args.dry_run)

    # Stage & commit
    files = task.get("files") or ["."]
    run_cmd(["git", "add", *files], dry_run=args.dry_run)
    code, status_out, _ = run_cmd(["git", "status", "--porcelain"], dry_run=args.dry_run)
    if status_out or args.dry_run:
        code, _, err = run_cmd(["git", "commit", "-m", task["commit_message"]], dry_run=args.dry_run)
        if code != 0 and not args.dry_run:
            print(f"Commit failed: {err}", file=sys.stderr)
            return 1

    if not args.dry_run:
        state["completed"].append(task["id"])
        save_state(state)
    print(f"Executed task {task['id']} on branch {task['branch']}.")
    return 0


def cmd_create_pr(args):
    token = require_token(args.dry_run)
    tasks = {t["id"]: t for t in get_dev_tasks()}
    task = tasks.get(args.task_id)
    if not task:
        print(f"Task '{args.task_id}' not found for {DEV_KEY}.", file=sys.stderr)
        return 1

    cfg = load_json(CONFIG_PATH)
    base_branch = cfg.get("base_branch", "main")
    gh_env = {"GH_TOKEN": token} if token else {}

    code, _, err = run_cmd(["git", "push", "-u", "origin", task["branch"]], dry_run=args.dry_run)
    if code != 0 and not args.dry_run:
        print(f"Push failed: {err}", file=sys.stderr)
        return 1

    pr_cmd = [
        "gh", "pr", "create",
        "--base", base_branch,
        "--head", task["branch"],
        "--title", task["pr_title"],
        "--body", task["pr_description"],
    ]
    code, out, err = run_cmd(pr_cmd, env=gh_env, dry_run=args.dry_run)
    if code != 0 and not args.dry_run:
        print(f"PR creation failed: {err}", file=sys.stderr)
        return 1

    if not args.dry_run:
        state = load_json(STATE_PATH, {"completed": [], "prs": {}})
        state["prs"][task["id"]] = out
        save_state(state)
    print(f"Created PR for {task['id']} -> {base_branch}: {out or '[dry-run]'}")
    return 0


def cmd_merge_pr(args):
    token = require_token(args.dry_run)
    gh_env = {"GH_TOKEN": token} if token else {}
    # Verify CI checks before merging (never bypass failing CI)
    code, checks_out, err = run_cmd(["gh", "pr", "checks", args.pr_ref], env=gh_env, dry_run=args.dry_run)
    if code != 0 and not args.dry_run:
        print(f"Cannot merge PR {args.pr_ref}: CI checks not passing.\n{err}", file=sys.stderr)
        return 1
    code, out, err = run_cmd(["gh", "pr", "merge", args.pr_ref, "--squash"], env=gh_env, dry_run=args.dry_run)
    if code != 0 and not args.dry_run:
        print(f"Merge failed: {err}", file=sys.stderr)
        return 1
    print(f"Merged PR {args.pr_ref}: {out or '[dry-run]'}")
    return 0


def cmd_report(args):
    state = load_json(STATE_PATH, {"completed": [], "prs": {}})
    tasks = get_dev_tasks()
    report = {
        "developer": DEV_KEY,
        "total_assigned": len(tasks),
        "completed_count": len(state.get("completed", [])),
        "prs_created": len(state.get("prs", {})),
    }
    print(json.dumps(report, indent=2))
    return 0


def main():
    parser = argparse.ArgumentParser(description="Developer 1 PR & Commit Automation")
    parser.add_argument("--dry-run", action="store_true", help="Print git/gh commands without executing")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("status")
    sub.add_parser("list-tasks")
    p_exec = sub.add_parser("execute-task")
    p_exec.add_argument("task_id")
    p_exec.add_argument("--force", action="store_true")

    p_pr = sub.add_parser("create-pr")
    p_pr.add_argument("task_id")

    p_merge = sub.add_parser("merge-pr")
    p_merge.add_argument("pr_ref")

    sub.add_parser("report")

    args = parser.parse_args()
    handlers = {
        "status": cmd_status,
        "list-tasks": cmd_list_tasks,
        "execute-task": cmd_execute_task,
        "create-pr": cmd_create_pr,
        "merge-pr": cmd_merge_pr,
        "report": cmd_report,
    }
    return handlers[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
