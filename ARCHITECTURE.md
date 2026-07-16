# Architecture Design

## Problem Statement

Low-code users want to learn from open-source projects but lack the implicit "reading framework" that experienced developers use. The goal is to externalize this framework as an AI skill that can analyze any codebase and produce a structured, readable report.

## Core Insight

ui-ux-pro-max proves that expert intuition can be decomposed into structured, searchable dimensions. We apply the same pattern to code reading.

The expert developer's unconscious reading process:
1. Scan directory structure → classify project type
2. Identify tech stack from config files → activate relevant mental models
3. Find entry points → trace execution flow
4. Recognize patterns → map code to known solutions
5. Evaluate quality → spot anti-patterns

## Architecture

### Phase 1: Lightweight (SKILL.md only)

Pure AI-driven analysis. SKILL.md defines:
- Analysis workflow steps
- Dimension checklist
- Output template

No custom scripts, no CSVs. AI uses its training knowledge + tool calls (Glob, Grep, Read) to analyze codebases.

### Phase 2: Reference Layer

Add `references/` with structured reading methodology:
- How to classify project types
- Common architecture pattern signatures
- Framework detection rules

### Phase 3: Knowledge Bases

Add `data/` CSVs for automated pattern matching:
- `tech-stacks.csv`: File fingerprints per language/framework
- `arch-patterns.csv`: Directory structure signatures
- `design-patterns.csv`: Code pattern signatures
- `reading-rules.csv`: Priority rules per project type

### Phase 4: Scripts

Add `scripts/` for automated scanning:
- `scanner.py`: File system scanner + pattern matcher
- `reporter.py`: Structured report formatter
- `analyze.py`: CLI entry point

## Three-Layer Analysis Model

Following the Primitive → Semantic → Component token model:

| Token Layer | Code Reading Equivalent |
|-------------|------------------------|
| Primitive (raw values) | Files, imports, function signatures — the concrete code |
| Semantic (purpose) | Architecture, patterns, data flow — what the code means |
| Component (usage) | Quality, maintainability, security — how well it's built |

## The 7-Question Framework (from Real User Session Data)

A low-code user reading an unfamiliar codebase naturally asks these questions in order.
The skill must answer ALL of them — not just #1 and #2.

| # | Question | What the User Actually Needs |
|---|----------|-----------------------------|
| 1 | "这个项目的代码架构是什么?" | Global bird's-eye view, directory map, one-sentence summary |
| 2 | "每个文件夹是做什么的?" | Per-directory responsibility explanation, why this organization |
| 3 | "这个核心概念是什么? 为什么要这样设计?" | Abstract concepts translated to "what problem does this solve" |
| 4 | "每个文件为什么存在? 没有会怎样?" | Existence reason + deletion consequence for each file |
| 5 | "这是固定数据还是动态生成? 数据从哪来?" | Data source tracing — textbook example vs live engine |
| 6 | "谁告诉谁该做什么? 控制流是怎样的?" | Instruction/control flow — which file commands which |
| 7 | "同类组件还有哪些? 它们的职责边界是什么?" | Horizontal comparison — ecosystem view, component boundaries |

## Design Decisions

1. **Report organized by reading path, not by technical hierarchy** — Output follows the 7-question sequence, which mirrors how beginners actually explore code
2. **Scan vs Search**: Unlike ui-ux-pro-max which searches a CSV, this skill must scan real code. The knowledge bases are used for *matching* (does this directory structure look like MVC?) not for *retrieval* (find me the best color).

2. **Multi-language by fingerprinting**: Before analysis, detect language from file extensions, config files, and directory conventions. Each language has different "entry point" rules.

3. **Remote repos via git clone**: For GitHub URLs, temporarily clone to a temp directory. For local paths, analyze in place.

4. **Output: Structured markdown report**: The report is the product. It should be readable by a human and usable as context for further AI conversations.
