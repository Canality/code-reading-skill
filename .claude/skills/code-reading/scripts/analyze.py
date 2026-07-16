"""CLI entry point for code-reading-skill.

Orchestrates the full analysis pipeline:
1. Scanner: scans the project directory for structural data
2. Reporter: generates a markdown report from scan data

Usage:
    python analyze.py <project_path> [--output <output_file>]
    python analyze.py <github_url> [--output <output_file>]

Examples:
    python analyze.py /path/to/project
    python analyze.py /path/to/project --output report.md
    python analyze.py https://github.com/user/repo --output report.md
"""

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import urlparse


def is_github_url(target: str) -> bool:
    parsed = urlparse(target)
    return parsed.netloc == "github.com" and len(parsed.path.strip("/").split("/")) >= 2


def clone_repo(url: str) -> str:
    """Shallow clone a GitHub repo to a temp directory."""
    tmpdir = tempfile.mkdtemp(prefix="code-reading-")
    result = subprocess.run(
        ["git", "clone", "--depth", "1", url, tmpdir],
        capture_output=True, text=True, timeout=120
    )
    if result.returncode != 0:
        raise RuntimeError(f"Clone failed: {result.stderr}")
    return tmpdir


def run_scanner(project_path: str) -> dict:
    """Run the scanner on a project path and return the data."""
    scanner_script = Path(__file__).parent / "scanner.py"
    result = subprocess.run(
        [sys.executable, str(scanner_script), project_path],
        capture_output=True, text=True, timeout=60
    )
    if result.returncode != 0:
        raise RuntimeError(f"Scanner failed: {result.stderr}")
    return json.loads(result.stdout)


def run_reporter(scan_data: dict) -> str:
    """Run the reporter with scan data via stdin."""
    reporter_script = Path(__file__).parent / "reporter.py"
    result = subprocess.run(
        [sys.executable, str(reporter_script)],
        input=json.dumps(scan_data),
        capture_output=True, text=True, timeout=30
    )
    if result.returncode != 0:
        raise RuntimeError(f"Reporter failed: {result.stderr}")
    return result.stdout


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        print("Usage: python analyze.py <project_path|github_url> [--output <file>]")
        sys.exit(1)

    target = sys.argv[1]
    output_file = None

    # Parse --output flag
    for i, arg in enumerate(sys.argv):
        if arg == "--output" and i + 1 < len(sys.argv):
            output_file = sys.argv[i + 1]

    temp_dir = None
    project_path = target

    try:
        # Step 1: Acquire codebase
        if is_github_url(target):
            print(f"Cloning {target}...")
            temp_dir = clone_repo(target)
            project_path = temp_dir
            print(f"Cloned to {temp_dir}")
        elif not Path(target).exists():
            print(f"Error: Path does not exist: {target}")
            sys.exit(1)

        # Step 2: Scan
        print(f"Scanning {project_path}...")
        scan_data = run_scanner(project_path)

        if "error" in scan_data:
            print(f"Scanner error: {scan_data['error']}")
            sys.exit(1)

        print(f"  Detected: {scan_data['tech_stack']['languages']}")
        print(f"  Type: {scan_data['project_type']}")
        print(f"  Files: {scan_data['file_count']}")
        print(f"  Entry points: {len(scan_data['entry_points'])}")
        print(f"  Tests: {len(scan_data['test_files'])}")

        # Step 3: Generate report
        print(f"Generating report...")
        report = run_reporter(scan_data)

        # Step 4: Output
        if output_file:
            Path(output_file).write_text(report, encoding="utf-8")
            print(f"Report written to {output_file}")
        else:
            print("\n" + "=" * 80)
            print(report)

    except subprocess.TimeoutExpired:
        print("Error: Operation timed out")
        sys.exit(1)
    except RuntimeError as e:
        print(f"Error: {e}")
        sys.exit(1)
    finally:
        # Cleanup
        if temp_dir and Path(temp_dir).exists():
            import shutil
            shutil.rmtree(temp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
