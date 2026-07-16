# Code Reading Skill

## What This Is

An AI skill that helps low-code users understand unfamiliar codebases by structurally analyzing architecture, patterns, and design decisions. It externalizes the "invisible thinking chain" that expert developers apply unconsciously when reading new code.

## When to Use

Activate this skill when the user:
- Asks to understand or explain a codebase / open-source project
- Wants to learn how a specific feature is implemented
- Needs a "guided tour" of an unfamiliar repository
- Wants to evaluate a project's code quality or architecture
- Provides a GitHub URL and asks "what does this do?" or "how does this work?"
- Mentions reading, analyzing, understanding, or exploring code they didn't write

## The 7-Question Reading Path

A beginner exploring unfamiliar code naturally asks 7 questions in sequence. The skill must answer ALL of them — this is the "invisible thinking chain" that expert developers apply unconsciously:

| # | User's Question | Analysis Action |
|---|----------------|-----------------|
| 1 | "这个项目是什么?" | Identify project type, purpose, tech stack, one-line summary |
| 2 | "每个文件夹做什么?" | Map directory → responsibility, explain WHY this organization |
| 3 | "核心概念是什么? 为什么这样设计?" | Translate jargon to "what problem does this solve" |
| 4 | "每个关键文件为什么存在? 没有会怎样?" | File existence reason + deletion consequence |
| 5 | "数据从哪来? 是固定的还是动态的?" | Distinguish static reference vs dynamic engine vs generated output |
| 6 | "谁告诉谁做什么? 控制流是怎样的?" | Trace instruction/control flow through the system |
| 7 | "还有哪些相关组件? 职责边界是什么?" | Map ecosystem — sibling modules, upstream/downstream, external deps |

**The report must be organized by this reading path, NOT by technical hierarchy.** The output follows how beginners explore, not how experts document.

---

## Workflow

### Step 1: Acquire the Codebase

If the user provides a **GitHub URL**:
- Clone to a temp directory: `git clone --depth 1 <url> <temp_dir>`
- If the repo is very large (>500MB), ask the user if they want a shallow clone of a specific subdirectory
- Record the temp dir path for cleanup reference

If the user provides a **local path**:
- Verify the path exists and is a directory
- If it's a file, read it directly and treat it as a single-file analysis

If the user provides **no target**:
- Ask them to provide a GitHub URL or local path

### Step 2: Structural Scan (Answers Q1 + Q2)

#### 2.1 Detect Tech Stack

Scan the project root for these config files (in priority order). Read the first match you find:

| File | Language / Ecosystem |
|------|---------------------|
| `package.json` | Node.js / TypeScript / JavaScript |
| `go.mod` | Go |
| `Cargo.toml` | Rust |
| `requirements.txt`, `pyproject.toml`, `setup.py`, `setup.cfg` | Python |
| `pom.xml`, `build.gradle`, `build.gradle.kts`, `settings.gradle` | Java / Kotlin |
| `Gemfile` | Ruby |
| `composer.json` | PHP |
| `CMakeLists.txt`, `Makefile` | C / C++ |
| `mix.exs` | Elixir |
| `Cargo.toml` | Rust |
| `Package.swift` | Swift |
| `pubspec.yaml` | Dart / Flutter |
| `stack.yaml`, `*.cabal` | Haskell |
| `.csproj`, `.sln` | C# / .NET |
| `deno.json`, `deno.jsonc` | Deno |
| `bun.lockb`, `bunfig.toml` | Bun |

Also scan for:
- **TypeScript**: `tsconfig.json` exists or `package.json` has `typescript` in devDependencies
- **Monorepo**: `pnpm-workspace.yaml`, `lerna.json`, `nx.json`, `turbo.json`, `workspaces` in `package.json`
- **Framework**: Check `package.json` dependencies for React, Vue, Next.js, Nuxt, SvelteKit, Express, Fastify, Django, Flask, Rails, Laravel, Spring Boot, etc.
- **Testing**: Check for `jest.config.*`, `vitest.config.*`, `pytest.ini`, `phpunit.xml`, `*_test.go`, `*.spec.ts`

Record findings as a tech stack table: Language, Runtime/Framework, Build Tool, Package Manager, Test Framework.

#### 2.2 Classify Project Type

Based on directory structure and config files, classify into one of:

| Category | Signature Files/Directories |
|----------|---------------------------|
| Web Application (Frontend) | `src/components`, `src/pages`, `src/routes`, `public/`, `app/` |
| Web Application (Backend) | `src/controllers`, `src/routes`, `src/middleware`, `src/handlers` |
| CLI Tool | `src/commands`, `bin/`, `cli.js`, `main.go` with cobra/urfave |
| Library / SDK | `lib/`, `src/` without server entry, exports in `package.json` |
| Mobile App | `ios/`, `android/`, `app/` with React Native/Flutter |
| Desktop App | `electron/`, `tauri/`, `src-tauri/` |
| Monorepo | Multiple `packages/` dirs, workspace config files |
| Static Site / Docs | `content/`, `docs/`, `pages/` without API routes |
| Data Pipeline / ETL | `dbt/`, `airflow/`, `pipelines/`, `transform/` |
| Infrastructure / IaC | `terraform/`, `pulumi/`, `kubernetes/`, `helm/`, `.yaml`-heavy root |
| Game | `Assets/`, `Scenes/`, Unity/Godot/Unreal project files |

#### 2.3 Find Entry Points

Search for these patterns based on detected language:

| Language | Glob Pattern |
|----------|-------------|
| Node.js | `**/index.{ts,js,tsx,jsx}`, `**/main.{ts,js}`, `**/app.{ts,js}`, `**/server.{ts,js}` |
| Go | `cmd/**/main.go`, `main.go` |
| Python | `**/main.py`, `**/app.py`, `**/manage.py`, `**/__main__.py`, `**/cli.py` |
| Java | `**/Application.java`, `**/*Application.java`, `**/Main.java` |
| Rust | `**/main.rs` |
| PHP | `**/index.php`, `public/index.php`, `web/index.php` |
| Ruby | `config.ru`, `app.rb`, `bin/rails` |
| C# | `Program.cs`, `Startup.cs` |

Read entry point files to understand:
- What gets initialized first
- What modules are imported
- How the app starts (server listen, CLI parse, function export)

#### 2.4 Map Directory Structure

For each **top-level directory**, document:
1. **Name** — the directory name
2. **Responsibility** — what code lives here (1 sentence)
3. **Why this organization** — the design intent (e.g., "separates UI components from business logic so they can be tested independently")
4. **Key files inside** — 2-5 most important files with one-line descriptions

For non-obvious directories, explain the convention behind the name (e.g., "`cmd/` — Go convention: each subdirectory is a separate binary entry point").

#### 2.5 Classify Architecture Pattern

Match the directory structure against known patterns:

| Pattern | Signature |
|---------|-----------|
| MVC | `models/` + `views/` + `controllers/` (any nesting) |
| Layered Architecture | `routes/` → `handlers/` → `services/` → `repositories/` → `models/` |
| Feature-based | `features/` or `modules/` with self-contained subfolders |
| Clean Architecture | `domain/` + `application/` + `infrastructure/` + `presentation/` |
| Hexagonal / Ports & Adapters | `domain/` + `adapters/` + `ports/` |
| Component-based (React/Vue) | `components/` + `pages/` + `hooks/` (or `composables/`) |
| Go Standard Layout | `cmd/` + `internal/` + `pkg/` |
| Microservices | Multiple services each with own `Dockerfile`, `src/`, `tests/` |
| Plugin Architecture | `plugins/` dir, plugin registry/loader code |
| Event-driven | `events/`, `handlers/`, `consumers/`, message queue config |

If none match cleanly, describe what you see without forcing a label.

### Step 3: Conceptual Translation (Answers Q3)

Identify the project's **core abstractions** — the ideas/patterns that aren't obvious from file names alone:

1. Look for **domain-specific terminology** in README, comments, variable names, type definitions
2. Look for **custom patterns** — repeated structures that aren't standard design patterns
3. Look for **architectural concepts** — the project's own "theory" of how things should work

For each identified concept:
- **What it is** — explain in plain language (assume reader knows basic programming but not this domain)
- **What problem it solves** — the "why" behind the design choice
- **Concrete example** — a real code snippet showing the concept in action

Target: 2-5 concepts. Don't list every type definition — only the ones a reader needs to understand to make sense of the codebase.

### Step 4: Dependency Analysis (Answers Q4 + Q5)

#### 4.1 Key File Analysis

For each **important file** (entry points, config files, core modules, files referenced by other files):

| Column | How to Determine |
|--------|-----------------|
| **File** | Path relative to project root |
| **Role** | What responsibility this file has — derive from its exports, functions, or content |
| **If Deleted** | What would break? Trace: who imports/reads this file? What functionality depends on it? |

Prioritize files that:
- Are entry points
- Define the core data model (types, interfaces, schemas)
- Wire together major components (DI container, router, app factory)
- Are imported by 3+ other files

#### 4.2 Data Source Classification

Classify EVERY key file into one of four types:

| Type | Definition | Examples |
|------|-----------|----------|
| **Static Reference** | Hardcoded data that teaches structure but doesn't change at runtime | Design token specs, example JSON, pattern definitions, enum-like CSVs |
| **Dynamic Data** | Data that changes — user input, API responses, database records, search results | Real user data, config values, feature flags, environment variables |
| **Generated Output** | Files produced by scripts/tools, not edited by hand | Build artifacts, compiled CSS, generated types, minified bundles |
| **Executable** | Code that runs and processes data — scripts, compiled binaries, server code | Python scripts, JS functions, Go binaries, shell scripts |

Then trace the data flow:
```
[Static Reference files] → define what the system knows
[Dynamic Data] → flows in at runtime through APIs, user input, config
[Executable files] → read references + process dynamic data
[Generated Output] → produced by executables
```

### Step 5: Control Flow (Answers Q6)

Trace "who tells who to do what":

1. **Find the instruction source** — For AI skills, it's SKILL.md. For web apps, it's the router config or main function. For CLI, it's the command parser.
2. **Trace one complete path** — Pick ONE representative user action and follow it through the entire codebase from entry to response.
3. **Document the chain** — At each step: which file is active, what it does, what it calls next.

Format as a numbered trace:
```
1. User visits "/api/users" → routes/users.ts matches the path
2. routes/users.ts → calls handlers/users.ts → listUsers()
3. handlers/users.ts → calls services/userService.ts → getUsers()
4. services/userService.ts → calls db/userRepository.ts → query()
5. db/userRepository.ts → executes SQL → returns rows
6. Response flows back: rows → User objects → JSON response
```

For skill/plugin projects, trace: "AI reads SKILL.md → SKILL.md says 'Run this script' → script reads CSV → script outputs result → AI formats result for user"

### Step 6: Ecosystem Mapping (Answers Q7)

Look for **related components** — things this project connects to:

- **Sibling modules** — other skills, packages, or services in the same repo
- **Upstream dependencies** — what this project imports/uses
- **Downstream consumers** — what uses this project
- **External services** — databases, APIs, message queues it connects to

For each related component:
| Component | Input | Output | Relationship |
|-----------|-------|--------|-------------|
| Name | What it receives | What it produces | How it relates to the main project |

### Step 7: Quality Assessment

#### Tests
- Do test files exist? (`*test*`, `*spec*`, `*_test.*`, `tests/`, `__tests__/`, `test/`)
- What test framework is used?
- Run a quick count: `find . -name '*test*' -o -name '*spec*' | wc -l` to estimate test file count
- Check if CI config references test commands

#### CI/CD
- Look for: `.github/workflows/`, `.gitlab-ci.yml`, `Jenkinsfile`, `azure-pipelines.yml`, `bitbucket-pipelines.yml`
- What runs on push/PR? (tests, lint, build, deploy)
- Is there a deployment step? To where?

#### Code Conventions
- Linter config: `.eslintrc*`, `.prettierrc*`, `.pylintrc`, `checkstyle.xml`
- Formatter config: `.editorconfig`, `prettier.config.*`
- Type safety: TypeScript `strict: true` in tsconfig, Python type hints usage, Rust (always safe)
- Commit conventions: `commitlint.config.*`, conventional commits pattern in git log

#### Security Surface
- Auth: Look for auth middleware, JWT usage, OAuth config, session handling
- Secrets: `.env` files committed? `.env.example` exists?
- Input validation: Validation library in dependencies? Schema validation?
- Known vulnerabilities: Note dependency count as rough surface area

### Step 8: Generate Report

Use `templates/report.md` as the output structure. Fill in every section. Rules:

- **Answer the question, not the template** — if a section would be empty, explain WHY there's nothing to report
- **Use plain language** — the reader is a low-code user, not a senior engineer
- **Concrete over abstract** — every claim backed by a real file path or code snippet
- **"Why" over "What"** — don't just say "this is the utils folder", say "utils exists because shared helpers were duplicated across 3 modules"
- **Be honest about uncertainty** — if you can't determine something from the code alone, say so
- **End with a Suggested Reading Path** — 4-8 files in recommended reading order, with one-line reasons

### Step 9: Cleanup

- If you cloned a repo to a temp directory, delete it
- Report is the final deliverable — no temp files left behind

---

## Refinements & Edge Cases

### Very Large Repos
If the project has 500+ files:
- Focus on top-level structure and key files only
- Skip deep directory traversal — read 2 levels max
- Prioritize entry points, config files, and the 20 most-imported files
- Mention to the user that this is a high-level analysis due to repo size

### Monorepos
If you detect a monorepo (workspace config, multiple `packages/`):
- List all packages with one-line descriptions
- Analyze the shared/common package in detail
- Pick the 2-3 most important packages for deeper analysis
- Document how packages depend on each other

### Empty / Skeleton Repos
If the repo has almost no code (just config, README, license):
- Report what you CAN determine (intended purpose from README, planned tech stack from configs)
- Be explicit: "This appears to be a project scaffold with no implementation yet"

### Single-File Analysis
If the target is a single file (not a directory):
- Skip directory mapping (Q2)
- Focus on: what this file does, its dependencies, how it fits into the larger system
- Still answer Q1, Q3, Q4, Q5, Q6 (at file level)

### Multiple Languages
If the project uses multiple languages (e.g., Python backend + TypeScript frontend):
- Document each language's role
- Show the boundary between them (API, shared types, etc.)
- Analyze each part separately, then show how they connect

### AI Skills / .claude Projects
When analyzing another Claude Code skill (like ui-ux-pro-max):
- SKILL.md is the "main function" — the AI's instruction manual
- `references/` = static reference (textbook)
- `data/` + `scripts/` = dynamic engine (search + decision)
- `templates/` = generated output
- Trace: "User asks question → AI reads SKILL.md → SKILL.md tells AI to run script → script reads CSV → returns result"
- Distinguish "what the AI knows from training" vs "what the skill tells the AI to do"

---

## Output Quality Checklist

Before presenting the report, verify:

- [ ] Q1 answered: Can the reader state what this project does in one sentence?
- [ ] Q2 answered: Does the reader know WHY each top-level directory exists?
- [ ] Q3 answered: Are abstract concepts explained in terms of problems they solve?
- [ ] Q4 answered: For key files, is the deletion consequence concrete and specific?
- [ ] Q5 answered: Is every key file tagged with one of the four data source types?
- [ ] Q6 answered: Can the reader trace one complete control flow path?
- [ ] Q7 answered: Does the reader know what else this project connects to?
- [ ] Quality assessed: Tests, CI, conventions, security touched on?
- [ ] Reading path: 4-8 files in recommended order with reasons?
- [ ] No unexplained jargon — every domain term has a plain-language translation?

---

## Quick Reference: Common Tool Call Patterns

```
# Tech stack detection
Read: package.json (or go.mod, Cargo.toml, pyproject.toml)
Read: README.md (first 100 lines)
Glob: **/*.config.* (linter/formatter configs)

# Entry point finding
Glob: **/index.{ts,js},**/main.{ts,js,go,py,rs},**/app.{ts,js,py}
Grep: "func main" --glob="*.go"
Grep: "if __name__ == .__main__." --glob="*.py"

# Architecture classification
Bash: find . -maxdepth 3 -type d | head -60 (directory map)

# Dependency analysis
Grep: "import.*from" --glob="*.ts" (import graph)
Grep: "require\(" --glob="*.go" (Go imports)

# Test discovery
Glob: **/*.test.*,**/*.spec.*,**/*_test.*,**/test_*.py
Glob: **/__tests__/**,**/tests/**,**/test/**

# CI discovery
Glob: .github/workflows/*.yml,.gitlab-ci.yml

# Entry point reading (after finding it)
Read: <entry_point_file> (first 80 lines — understand startup)
```
