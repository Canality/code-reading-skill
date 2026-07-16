# Conversation Summary — 2026-07-15

## Context

The user (a low-code user learning to navigate open-source codebases) spent the session analyzing the architecture of [ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill). Through the analysis, they developed an idea for a new skill that applies the same structured-decomposition approach to the problem of "understanding unfamiliar project code."

## Meta-Insight: The User's Learning Path IS the Data

The most valuable data from this session is the user's own question progression. A low-code user encountering a complex project naturally asks questions in a specific order — this sequence reveals the **invisible thinking chain** that experienced developers have internalized but beginners lack.

### Real Learning Path (Today's Session)

```
Q1: "这个项目的代码架构是什么?"
    → 需要: 全局鸟瞰, 目录地图, 一句话概述
    → 对应分析维度: Layer 1 — Quick Overview

Q2: ".claude/skills/design-system/ 下面的文件夹分别做什么?"
    → 需要: 每个目录的职责解释, 为什么这样组织
    → 对应分析维度: 目录职责映射

Q3: "token是什么? 什么叫生成三层design token?"
    → 需要: 用具体代码例子解释抽象概念, 从功能出发而非术语定义
    → 对应分析维度: 概念翻译 —— 把专业术语翻译成"解决了什么问题"

Q4: "references文件夹下面的文件具体作用是什么, 为什么需要, 没有会怎样?"
    → 需要: 每个文件的存在理由, 缺失的后果, 文件之间的协作关系
    → 对应分析维度: 依赖关系 + 设计意图

Q5: "如果primitive-tokens.md写死了原材料, 设计不就固定了吗?"
    → 需要: 澄清"教科书 vs 数据引擎"的分工, 静态参考 vs 动态搜索
    → 对应分析维度: 架构中的两层分工 —— 这是专家的隐性知识

Q6: "AI怎么知道reference是参考书?"
    → 需要: 追踪控制流 —— AI 不是自己推断的, 是 SKILL.md 指令告诉它的
    → 对应分析维度: 指令机制 —— "谁告诉谁做什么"

Q7: "其他6个skill是干什么的, 和design-system有什么区别?"
    → 需要: 横向对比 —— 7个skill的职责边界, 输入输出, 协作关系
    → 对应分析维度: 生态全景 —— 不止看一个, 要看所有组件怎么协作
```

### What This Reveals About the "Invisible Thinking Chain"

专家开发者在看一个项目时, 会**自动**应对这7个问题:
1. 全局概览 (What is this?)
2. 目录职责 (Why is it organized this way?)
3. 核心概念翻译 (What do these terms actually mean?)
4. 文件存在理由 (Why does each file exist? What happens without it?)
5. 数据源 vs 参考资料 (Is this live data or a textbook example?)
6. 控制流 / 指令源 (Who tells who to do what?)
7. 组件职责边界 (How do the pieces fit together?)

**这些就是 code-reading-skill 需要外化的隐形思维链。** 一个完整的代码阅读报告, 必须覆盖这7个问题, 而不能只是堆砌文件列表和术语定义。

### Design Implication

SKILL.md 的分析流程不能只是一个"文件分类器"——它必须是一个**问答生成器**。对每个被分析的项目, AI 要像今天的对话一样, 主动生成并回答这7类问题。输出报告应该按"一个初学者的阅读路径"来组织, 而不是按"技术专家的文档结构"来组织。

---

## Key Insights from ui-ux-pro-max Analysis

### Architecture Pattern: Single Source of Truth + Multi-Platform Sync

```
src/ui-ux-pro-max/          ← Source of truth (CSV data + Python scripts + templates)
        ↓ sync:assets
cli/assets/                 ← Bundled into npm package
.claude/skills/ui-ux-pro-max/ ← Claude Code local skill
```

No symlinks (Windows compatibility). Every copy independently committed, checked by CI.

### The Two-Library Pattern

| Layer | Content | Role |
|-------|---------|------|
| `references/` | Static .md documents | **Textbook** — teaches AI the concept and structure |
| `data/` + `scripts/` | CSV knowledge bases + Python search | **Engine** — dynamically selects from options based on user input |

The AI is told via SKILL.md instructions to **run scripts for decisions**, not to read references for data. References are for learning patterns, data/CSVs are for making choices.

### The Decomposition Approach

ui-ux-pro-max decomposes "UI/UX design" into searchable dimensions:

| Domain | CSV | Scale |
|--------|-----|-------|
| Product Type | products.csv | 192 categories |
| Style | styles.csv | 84 styles |
| Color Palette | colors.csv | 192 palettes |
| Typography | typography.csv | 74 font pairings |
| Landing Page | landing.csv | 34 patterns |
| UX Guidelines | ux-guidelines.csv | 98 rules |
| Industry Reasoning | ui-reasoning.csv | 161 rules |
| Charts | charts.csv | 25 types |
| Icons | icons.csv | 104 entries |
| Motion | motion.csv | 16 GSAP presets |

### Skill Ecosystem (7 skills under .claude/skills/)

1. `ui-ux-pro-max` — Design decision search engine → "WHAT should I use?"
2. `brand` — Brand identity management → "What is the company's existing brand?"
3. `design-system` — Token architecture + slide generation → "HOW to encode design into maintainable code?"
4. `ui-styling` — Concrete implementation with shadcn/ui + Tailwind → "BUILD it"
5. `slides` — Lightweight slide generation → "Make a pitch deck"
6. `banner-design` — Banner/image asset generation → "Make visual assets"
7. `design` — Meta-skill / unified router → dispatches to the above

### Design System Skill Deep Dive

The `design-system` skill has a particularly instructive architecture:

```
.claude/skills/design-system/
├── SKILL.md              ← Workflow instructions for AI
├── data/                 ← Decision CSVs (8 files)
│   ├── slide-strategies.csv   ← 15 deck structures + emotion arcs
│   ├── slide-layouts.csv      ← 25 layout templates
│   ├── slide-layout-logic.csv ← Goal → layout decision rules
│   ├── slide-typography.csv   ← Typography decisions
│   ├── slide-color-logic.csv  ← Emotion → color mapping
│   ├── slide-backgrounds.csv  ← Background strategies
│   ├── slide-copy.csv         ← 25 copywriting formulas
│   └── slide-charts.csv       ← 25 chart types + Chart.js config
├── scripts/              ← Execution layer (9 files)
│   ├── generate-tokens.cjs    ← JSON → CSS variable compiler
│   ├── validate-tokens.cjs    ← Scans codebase for hardcoded values
│   ├── search-slides.py       ← BM25 slide search CLI
│   ├── generate-slide.py      ← Single slide HTML generator
│   └── ...
├── references/           ← Textbook layer (7 files)
│   ├── token-architecture.md  ← Three-layer token model overview
│   ├── primitive-tokens.md    ← Raw value layer spec
│   ├── semantic-tokens.md     ← Purpose aliases layer spec
│   ├── component-tokens.md    ← Component-specific layer spec
│   ├── component-specs.md     ← Component construction blueprints
│   ├── states-and-variants.md ← Interaction behavior manual
│   └── tailwind-integration.md← Framework landing guide
└── templates/            ← Starter templates
    └── design-tokens-starter.json
```

### Key Architectural Lessons for the New Skill

1. **SKILL.md is the instruction manual** — AI doesn't "infer" what to do; it's told explicitly via step-by-step workflows and verb choices ("Load:" vs "Run:")
2. **references/ = textbook, data/ + scripts/ = engine** — References teach patterns; CSVs + search make dynamic decisions
3. **Three-layer token model as analogy** — Primitive (raw values) → Semantic (purpose) → Component (usage) can be adapted for code analysis
4. **"Master + Overrides" persistence pattern** — Global analysis + per-page/per-module overrides
5. **Design dials (variance/motion/density)** — Optional tuning parameters that bias output without mandatory configuration

## The New Skill Concept

Apply decomposition approach to "understanding unfamiliar codebases."

### Three-Layer Analysis Model

**Layer 1 — Quick Overview (5 minutes)**
- One-line summary
- Tech stack identification
- Architecture pattern
- Entry points
- Directory map

**Layer 2 — Deep Understanding**
- Data flow tracing
- Design pattern recognition
- Dependency graph
- Configuration management
- Error handling strategy

**Layer 3 — Quality Assessment**
- Test coverage & strategy
- CI/CD pipeline
- Code conventions
- Security posture

### Architecture Mapping to ui-ux-pro-max

```
ui-ux-pro-max              →     code-reading-skill
─────────────────────────────────────────────────
data/products.csv          →    data/arch-patterns.csv
data/styles.csv            →    data/design-patterns.csv
data/colors.csv            →    data/tech-stacks.csv
data/ux-guidelines.csv     →    data/code-smells.csv
data/ui-reasoning.csv      →    data/reading-rules.csv
scripts/search.py          →    scripts/analyze.py
scripts/core.py            →    scripts/scanner.py
SKILL.md                   →    SKILL.md
```

Key difference: ui-ux-pro-max searches a static CSV; code-reading-skill scans real code and matches against knowledge bases.

## Decisions Made

1. **Lightweight first, heavyweight later** — Start with structured SKILL.md + AI reasoning, gradually build CSV knowledge bases
2. **Project location**: `D:/Project/code-reading-skill/`
3. **Project name**: `code-reading-skill` (simple and descriptive)
4. **Next session**: Detailed design and development, starting with SKILL.md

## Next Steps (Tomorrow)

- [ ] Draft complete SKILL.md with analysis workflow
- [ ] Create reference: reading-guide.md
- [ ] Create template: report.md
- [ ] Define tech-stacks.csv schema and first entries
- [ ] Discuss CLI vs pure-AI approach for initial version
