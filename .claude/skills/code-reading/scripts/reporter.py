"""Report formatter for code-reading-skill.

Takes scanner JSON output and produces a structured markdown report
following the 7-question reading path defined in the skill specification.
"""

import json
import sys
from datetime import datetime


def generate_report(scan_data: dict, extra_sections: dict = None) -> str:
    """Generate a complete markdown report from scan data."""
    sections = []
    sections.append(_q1_overview(scan_data))
    sections.append(_q2_directories(scan_data))
    sections.append(_q3_concepts_placeholder(scan_data))
    sections.append(_q4_files_placeholder(scan_data))
    sections.append(_q5_data_sources_placeholder(scan_data))
    sections.append(_q6_control_flow_placeholder(scan_data))
    sections.append(_q7_ecosystem_placeholder(scan_data))
    sections.append(_quality_assessment(scan_data))

    if extra_sections:
        for section_name, content in extra_sections.items():
            sections.append(f"## {section_name}\n\n{content}")

    sections.append(_reading_path(scan_data))

    return "\n\n".join(sections)


def _q1_overview(data: dict) -> str:
    """Q1: What is this project?"""
    name = data.get("project_name", "Unknown")
    tech = data.get("tech_stack", {})
    ptype = data.get("project_type", "unknown")
    arch = data.get("architecture_pattern", ["none"])

    lines = [
        f"# Code Reading Report: {name}",
        f"> Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')} | Analyzer: code-reading-skill",
        "",
        "---",
        "",
        "## Q1: What is this project?",
        "",
        "### One-Line Summary",
        "_{{PROJECT_SUMMARY}}_",
        "",
        "### Detected Tech Stack",
        "| Layer | Value |",
        "|-------|-------|",
    ]

    langs = ", ".join(tech.get("languages", [])) or "_{{LANGUAGE}}_"
    lines.append(f"| Language | {langs} |")

    frameworks = ", ".join(tech.get("frameworks", [])) or "_{{FRAMEWORKS}}_"
    if frameworks:
        lines.append(f"| Framework | {frameworks} |")

    pm = tech.get("package_manager") or "_{{PACKAGE_MANAGER}}_"
    lines.append(f"| Package Manager | {pm} |")

    configs = ", ".join(tech.get("config_files_found", [])) or "_{{CONFIG_FILES}}_"
    lines.append(f"| Config Files Found | {configs} |")

    lines.extend([
        "",
        f"### Project Type",
        f"{ptype}",
        "",
        f"### Architecture Pattern(s)",
        f"{', '.join(arch)}",
        "",
        f"### File Count (approximate)",
        f"{data.get('file_count', 'N/A')}",
        "",
    ])

    warnings = data.get("warnings", [])
    if warnings:
        lines.append("### Warnings")
        for w in warnings:
            lines.append(f"- {w}")
        lines.append("")

    return "\n".join(lines)


def _q2_directories(data: dict) -> str:
    """Q2: What does each directory do?"""
    lines = [
        "---",
        "",
        "## Q2: What does each directory do?",
        "",
        "### Directory Map",
        "",
        "| Directory | Files | Subdirectories | Likely Responsibility |",
        "|-----------|-------|----------------|----------------------|",
    ]

    dirs = data.get("directories", [])
    for d in dirs:
        subdirs = ", ".join(d.get("subdirs", [])[:5]) or "-"
        lines.append(f"| `{d['name']}/` | {d['file_count']} | {subdirs} | _{{RESPONSIBILITY}}_{d['name']}_ |")

    lines.extend([
        "",
        "> **Note**: Responsibilities marked with `_` are placeholders. ",
        "> The AI will fill these in during the deep analysis pass.",
        "",
    ])

    return "\n".join(lines)


def _q3_concepts_placeholder(data: dict) -> str:
    return """---

## Q3: What are the core concepts, and why are they designed this way?

> **AI Task**: Identify 2-5 core abstractions from the codebase. For each:
> - What it is (plain language)
> - What problem it solves
> - Concrete code example

{{CONCEPTS_SECTION}}"""


def _q4_files_placeholder(data: dict) -> str:
    lines = [
        "---",
        "",
        "## Q4: Why does each key file exist? What breaks without it?",
        "",
        "### Entry Points",
        "",
    ]

    entry_points = data.get("entry_points", [])
    if entry_points:
        for ep in entry_points[:10]:
            lines.append(f"- `{ep}`")
    else:
        lines.append("_No entry points detected_")

    lines.extend([
        "",
        "### Key File Analysis",
        "",
        "> **AI Task**: For each key file (entry points, config, core modules), document:",
        "> - Its role in the system",
        "> - What breaks if you delete it",
        "",
        "| File | Role | If Deleted... |",
        "|------|------|---------------|",
        "{{FILE_ANALYSIS_ROWS}}",
        "",
    ])

    return "\n".join(lines)


def _q5_data_sources_placeholder(data: dict) -> str:
    return """---

## Q5: Where does the data come from?

> **AI Task**: Classify every key file into one of four types:
> - **Static Reference**: Hardcoded data that teaches structure (textbook examples, pattern definitions)
> - **Dynamic Data**: Data that changes at runtime (user input, API responses, config values)
> - **Generated Output**: Files produced by scripts/tools, not edited by hand
> - **Executable**: Code that runs and processes data

| Type | Files | Explanation |
|------|-------|-------------|
{{DATA_SOURCE_ROWS}}

### Data Flow
```
{{DATA_FLOW_DIAGRAM}}
```"""


def _q6_control_flow_placeholder(data: dict) -> str:
    return """---

## Q6: Who tells who to do what?

> **AI Task**: Trace one complete control flow path through the system.
> Pick one representative user action and follow it from entry to response.

### Control Flow Trace
```
{{CONTROL_FLOW_TRACE}}
```

### Instruction Sources
| File | Role | Tells Who | To Do What |
|------|------|-----------|------------|
{{INSTRUCTION_SOURCE_ROWS}}"""


def _q7_ecosystem_placeholder(data: dict) -> str:
    return """---

## Q7: What are the related components, and what are their boundaries?

> **AI Task**: Map the ecosystem around this project:
> - Sibling modules/packages in the same repo
> - External dependencies the project imports
> - External services it connects to (databases, APIs, message queues)

### Component Boundaries
| Component | Input | Output | Relationship |
|-----------|-------|--------|-------------|
{{COMPONENT_BOUNDARY_ROWS}}

### Dependency Map
```
{{DEPENDENCY_MAP}}
```"""


def _quality_assessment(data: dict) -> str:
    """Quality assessment section."""
    test_files = data.get("test_files", [])
    ci_files = data.get("ci_files", [])
    warnings = data.get("warnings", [])

    lines = [
        "---",
        "",
        "## Quality Assessment",
        "",
    ]

    # Tests
    lines.append("### Tests")
    if test_files:
        lines.append(f"**{len(test_files)} test-related files found:**")
        for tf in test_files[:10]:
            lines.append(f"- `{tf}`")
    else:
        lines.append("**No test files detected.**")
    lines.append("")

    # CI/CD
    lines.append("### CI/CD")
    if ci_files:
        for cf in ci_files:
            lines.append(f"- `{cf}`")
    else:
        lines.append("**No CI/CD configuration detected.**")
    lines.append("")

    # Code conventions
    lines.extend([
        "### Code Conventions",
        "_{{CODE_CONVENTIONS}}_",
        "",
        "### Security Notes",
        "_{{SECURITY_NOTES}}_",
        "",
    ])

    if warnings:
        lines.append("### Scanner Warnings")
        for w in warnings:
            lines.append(f"- {w}")
        lines.append("")

    return "\n".join(lines)


def _reading_path(data: dict) -> str:
    """Suggested reading path."""
    entry_points = data.get("entry_points", [])
    lines = [
        "---",
        "",
        "## Suggested Reading Path",
        "",
        "> **AI Task**: Recommend 4-8 files in reading order, with one-line reasons.",
        "",
    ]

    if entry_points:
        lines.append("### Entry Points Found")
        for ep in entry_points[:5]:
            lines.append(f"- `{ep}`")
        lines.append("")

    lines.extend([
        "### Recommended Order",
        "1. `{{ENTRY_POINT}}` — {{WHY_START_HERE}}",
        "2. `{{NEXT_FILE}}` — {{WHY_NEXT}}",
        "3. `{{NEXT_FILE}}` — {{WHY_NEXT}}",
        "4. `{{NEXT_FILE}}` — {{WHY_NEXT}}",
        "",
    ])

    return "\n".join(lines)


def main():
    if sys.stdin.isatty():
        print("Usage: python scanner.py <project_path> | python reporter.py")
        print("       or: python reporter.py < report_data.json")
        sys.exit(1)

    data = json.load(sys.stdin)
    report = generate_report(data)
    print(report)


if __name__ == "__main__":
    main()
