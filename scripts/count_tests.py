"""Count executable test files across backend, frontend Vitest, and Playwright E2E."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def count_tests():
    backend_tests = sorted((ROOT / "backend" / "tests").rglob("test_*.py"))
    frontend_unit = sorted((ROOT / "frontend" / "src" / "tests").rglob("*.test.jsx")) + sorted(
        (ROOT / "frontend" / "src" / "tests").rglob("*.test.js")
    )
    e2e_tests = sorted((ROOT / "frontend" / "e2e").rglob("*.spec.js"))

    non_empty_backend = [p for p in backend_tests if p.stat().st_size > 0]
    non_empty_frontend = [p for p in frontend_unit if p.stat().st_size > 0]
    non_empty_e2e = [p for p in e2e_tests if p.stat().st_size > 0]

    total = len(non_empty_backend) + len(non_empty_frontend) + len(non_empty_e2e)
    report = {
        "backend_test_files": len(non_empty_backend),
        "frontend_vitest_files": len(non_empty_frontend),
        "playwright_e2e_files": len(non_empty_e2e),
        "total_test_files": total,
        "within_101_to_199_range": 101 <= total <= 199,
    }
    print(json.dumps(report, indent=2))
    return 0 if report["within_101_to_199_range"] else 1


if __name__ == "__main__":
    sys.exit(count_tests())
