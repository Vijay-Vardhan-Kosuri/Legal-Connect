"""Measure meaningful development LOC across LegalConnect (excluding vendor, migrations, caches)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

EXCLUDED_DIRS = {
    "node_modules",
    "venv",
    ".venv",
    "__pycache__",
    "dist",
    "build",
    ".git",
    ".pytest_cache",
    "migrations",
    "playwright-report",
    "test-results",
    "staticfiles",
    "media",
}

CODE_EXTENSIONS = {".py", ".js", ".jsx", ".ts", ".tsx", ".css", ".html", ".yml", ".yaml", ".json", ".md"}


def count_file_loc(path: Path) -> int:
    try:
        lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    except OSError:
        return 0
    return sum(1 for line in lines if line.strip())


def scan_directory(base: Path) -> dict:
    total = 0
    files = 0
    if not base.exists():
        return {"files": 0, "loc": 0}
    for p in base.rglob("*"):
        if not p.is_file():
            continue
        if any(part in EXCLUDED_DIRS for part in p.parts):
            continue
        if p.suffix.lower() not in CODE_EXTENSIONS:
            continue
        loc = count_file_loc(p)
        total += loc
        files += 1
    return {"files": files, "loc": total}


def main():
    frontend_src = scan_directory(ROOT / "frontend" / "src")
    frontend_tests = scan_directory(ROOT / "frontend" / "src" / "tests")
    frontend_e2e = scan_directory(ROOT / "frontend" / "e2e")
    backend_apps = scan_directory(ROOT / "backend" / "apps")
    backend_config = scan_directory(ROOT / "backend" / "config")
    backend_tests = scan_directory(ROOT / "backend" / "tests")
    scripts_dir = scan_directory(ROOT / "scripts")
    docs_dir = scan_directory(ROOT / "docs")
    workflows_dir = scan_directory(ROOT / ".github")

    frontend_app_loc = max(0, frontend_src["loc"] - frontend_tests["loc"])
    backend_app_loc = backend_apps["loc"] + backend_config["loc"]
    tests_loc = frontend_tests["loc"] + frontend_e2e["loc"] + backend_tests["loc"]
    supporting_loc = scripts_dir["loc"] + docs_dir["loc"] + workflows_dir["loc"]
    total_loc = frontend_app_loc + backend_app_loc + tests_loc + supporting_loc

    report = {
        "frontend_app_loc": frontend_app_loc,
        "backend_app_loc": backend_app_loc,
        "tests_loc": tests_loc,
        "supporting_loc": supporting_loc,
        "total_meaningful_loc": total_loc,
    }
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
