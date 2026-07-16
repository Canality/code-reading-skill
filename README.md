# Code Reading Skill

AI-powered codebase reading companion for low-code users. Helps you understand any GitHub project by structurally analyzing its architecture, patterns, and design decisions.

## Status

Early design phase. Project scaffolded on 2026-07-15, detailed development TBD.

## Core Design Insight

This project was born from analyzing [ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill). The key insight is:

> **Expert developers have an invisible thinking chain when reading unfamiliar code. Low-code users don't. This skill externalizes that chain.**

The thinking chain was discovered by observing a real beginner's learning path through a complex project. It consists of 7 questions, asked in natural order:

1. What is this project? (overview)
2. What does each directory do? (organization)
3. What do these terms mean, and why this design? (concept translation)
4. Why does each file exist? What breaks without it? (dependency reasoning)
5. Where does the data come from — static or dynamic? (data source tracing)
6. Who tells who to do what? (control flow)
7. What are the related parts, and what are their boundaries? (ecosystem mapping)

## Architecture

```
code-reading-skill/
├── README.md                          ← This file
├── ARCHITECTURE.md                    ← Architecture design doc
├── CONVERSATION_SUMMARY.md            ← Full ideation session record + learning path data
└── .claude/
    └── skills/
        └── code-reading/
            ├── SKILL.md               ← AI skill definition (7-question workflow)
            ├── data/                  ← Knowledge bases (Phase 3)
            ├── scripts/               ← Analysis + scanner scripts (Phase 4)
            ├── references/            ← Methodology references (Phase 2)
            │   └── reading-guide.md
            └── templates/             ← Output templates
                └── report.md          ← Structured report (7-question format)
```

## Design Principles

1. **Output follows reading path, not technical hierarchy** — Report mirrors how beginners explore, not how experts document
2. **Concept translation over terminology** — Every abstract term gets a "what problem does this solve" explanation
3. **"Why" over "what"** — Directory maps include responsibility reasoning; file lists include deletion consequences
4. **Data source classification** — Every file is tagged as static-reference / dynamic-data / generated-output / executable
5. **Light first, then heavy** — Phase 1 = pure SKILL.md + AI reasoning; Phase 2 = references; Phase 3 = CSV knowledge bases; Phase 4 = automated scanners

## Roadmap

- [x] Ideation & learning path discovery (2026-07-15)
- [x] 7-question framework defined
- [x] Project scaffold (2026-07-15)
- [x] Phase 1: Complete SKILL.md + report template (2026-07-16)
- [x] Phase 2: Build references/ methodology docs (2026-07-16)
- [x] Phase 3: Build data/ knowledge bases (2026-07-16)
- [x] Phase 4: Build scripts/ automated scanners (2026-07-16)
