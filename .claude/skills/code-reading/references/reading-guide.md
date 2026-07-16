# Code Reading Methodology

A practical methodology for reading and understanding unfamiliar codebases. This reference is loaded by the AI when the skill runs — it provides the "textbook knowledge" that informs the analysis.

---

## The Three-Pass Approach

### Pass 1: Structure (5-10 minutes)

Goal: Understand what the project is and how it's organized. Don't read a single line of implementation code yet.

1. **Read README first** — It tells you the project's purpose, setup steps, and often a quickstart example
2. **Scan top-level directory** — Each folder name should suggest its role; if it doesn't, that's worth noting
3. **Identify tech stack from config files** — `package.json`, `go.mod`, `pyproject.toml`, etc.
4. **Find the entry point** — Where does execution start?
5. **Classify the architecture pattern** — MVC, layered, microservices, monolith, etc.

At the end of Pass 1, you should be able to answer: "What does this project do, in one sentence?"

### Pass 2: Flow (20-30 minutes)

Goal: Understand how data and control flow through the system. Now you read code — but selectively.

1. **Start from entry point, trace one complete path** — Pick the simplest user action (e.g., "visit home page" or "run the default command") and follow it end to end
2. **Map module boundaries** — Where does one module end and another begin? What data crosses the boundary?
3. **Identify external dependencies** — What does this project NOT implement itself? Database? Cache? Third-party API?
4. **Trace configuration loading** — How does the app know what environment it's in? Where do settings come from?
5. **Trace error handling** — When something fails, what happens? Does it crash, retry, log, or fail silently?

At the end of Pass 2, you should be able to answer: "Walk me through what happens when a user does X."

### Pass 3: Quality (10-15 minutes)

Goal: Evaluate how well the project is built.

1. **Check for tests** — Do they exist? What framework? What's tested — unit, integration, e2e?
2. **Read CI/CD config** — What runs on every push? Tests? Lint? Type check? Build? Deploy?
3. **Check for code quality tools** — Linter, formatter, type checker — are they configured? Strict or lenient?
4. **Review security patterns** — Auth mechanism, input validation, secret management, dependency count
5. **Spot anti-patterns** — God files (1000+ lines), circular imports, commented-out code, TODO graveyards

At the end of Pass 3, you should be able to answer: "How confident would I be deploying this to production?"

---

## Project Type Signatures

### Web Application (Frontend SPA)

```
Typical structure:
src/
├── components/     ← Reusable UI pieces (Button, Modal, Card)
├── pages/          ← Route-level components (HomePage, UserProfile)
├── hooks/          ← Custom React hooks or Vue composables
├── services/       ← API call functions
├── store/          ← State management (Redux, Zustand, Pinia)
├── utils/          ← Pure helper functions
└── App.tsx         ← Root component + router setup

Key files:
- package.json     → framework: react, vue, svelte, solid
- tsconfig.json    → TypeScript? strict mode?
- vite.config.ts   → Build tool (Vite, Webpack, Turbopack)
- tailwind.config  → Styling: Tailwind, CSS Modules, styled-components

What to look for:
- Routing library (react-router, vue-router, tanstack-router)
- State management choice (context, redux, zustand, pinia)
- Data fetching pattern (react-query, swr, apollo, fetch in useEffect)
- Component composition style (props drilling, compound components, slots)
```

### Web Application (Backend API)

```
Typical structure:
src/
├── routes/         ← URL → handler mapping
├── controllers/    ← Request parsing, response formatting
├── services/       ← Business logic
├── repositories/   ← Database access (or models/, or dal/)
├── middleware/      ← Auth, logging, CORS, rate limiting
├── models/         ← Data structures, ORM entities
├── utils/          ← Helpers
└── app.ts          ← Server setup, middleware registration

Key files:
- package.json/go.mod/pyproject.toml → runtime + framework
- Dockerfile         → Containerization
- docker-compose.yml → Local dev services (DB, cache, etc.)
- migrations/        → Database schema changes

What to look for:
- API style: REST, GraphQL, gRPC, tRPC
- Auth mechanism: JWT, session, OAuth, API keys
- Validation library: zod, joi, class-validator, pydantic
- ORM choice: Prisma, TypeORM, SQLAlchemy, GORM
- Error handling: global error handler? try-catch in every controller?
```

### CLI Tool

```
Typical structure:
src/
├── commands/       ← One file per subcommand
├── lib/            ← Shared logic
├── utils/          ← Helpers
└── cli.ts          ← Entry point, argument parsing

Key files:
- package.json → "bin" field for npm CLI, "main" for entry
- README → Usage examples, command reference

What to look for:
- Argument parser: commander, yargs, cobra, clap
- Output formatting: chalk, ora, ink (terminal UI), plain stdout
- Config file loading: cosmiconfig, viper, custom
- How it handles stdin/stdout piping
```

### Library / SDK

```
Typical structure:
src/
├── index.ts        ← Public API surface (what consumers import)
├── lib/            ← Implementation (not imported directly)
├── types/          ← Public type exports
└── __tests__/

Key files:
- package.json → "main", "module", "types", "exports" fields
- README → API reference, quickstart

What to look for:
- Public vs internal API boundary (what's exported from index?)
- Tree-shakeability (sideEffects: false in package.json?)
- Bundle size concern (heavy deps?)
- Documentation: JSDoc, typedoc, separate docs site?
```

### Monorepo

```
Typical structure:
packages/
├── shared/         ← Common types, utilities
├── web/            ← Frontend app
├── api/            ← Backend app
├── cli/            ← Command-line tool
└── config/         ← Shared ESLint, TypeScript, Prettier configs

Key files:
- pnpm-workspace.yaml, lerna.json, nx.json, turbo.json
- package.json → "workspaces" field
- tsconfig.json → "references" for project references

What to look for:
- Inter-package dependency graph
- Build order (which packages depend on which?)
- Shared config extraction (how much is DRY'd?)
- Versioning strategy: independent or lockstep?
```

---

## Architecture Pattern Signatures

### MVC (Model-View-Controller)

```
Signature: models/ + views/ + controllers/ appearing together
Framework markers: Rails, Django, Laravel, Spring MVC, ASP.NET MVC

Reading order:
1. routes.rb / urls.py → URL structure
2. controllers/ → What happens when a URL is hit
3. models/ → What data shapes exist
4. views/ → How data is rendered to HTML/JSON
```

### Layered Architecture (Controller → Service → Repository)

```
Signature: routes → handlers/controllers → services → repositories/models
Framework markers: NestJS, Spring Boot, Express (manual layering)

Reading order:
1. routes/ or controller decorators → API surface
2. services/ → Business rules
3. repositories/ or models/ → Data access
4. middleware/ → Cross-cutting concerns (auth, logging)
```

### Clean Architecture / Hexagonal

```
Signature: domain/ + application/ + infrastructure/ (or ports/ + adapters/)
Framework markers: Rare in JS/TS; common in Go, Java, .NET enterprise apps

Reading order:
1. domain/ → Core business entities (no framework imports!)
2. application/ → Use cases, ports (interfaces)
3. infrastructure/ → Concrete implementations (DB, HTTP, messaging)
4. presentation/ → HTTP/CLI/UI adapters
```

### Feature-Based / Modular

```
Signature: features/ or modules/ with self-contained subdirectories
Framework markers: Growing trend in React/Next.js apps

Reading order:
1. Pick one feature directory → Read its index.ts
2. Trace dependencies between features
3. Look for a shared/common module

Key insight: Each feature should be independently testable and potentially extractable
```

### Plugin Architecture

```
Signature: plugins/ directory, plugin registry, dynamic loading
Common patterns: webpack plugins, VS Code extensions, Figma plugins, bot frameworks

Reading order:
1. Plugin interface/type definition → What must every plugin implement?
2. Plugin loader → How are plugins discovered and loaded?
3. One example plugin → Concrete implementation
```

---

## Language-Specific Reading Rules

### JavaScript / TypeScript

| Signal | What It Means |
|--------|---------------|
| `tsconfig.json` with `strict: true` | Team cares about type safety |
| `eslint.config.*` with many rules | Team has strong opinions about code style |
| `jest.config.*` / `vitest.config.*` | Tests exist; check coverage thresholds |
| `"type": "module"` in package.json | ES modules, not CommonJS |
| Path aliases in tsconfig (`@/`, `~/`) | Organized imports; project is large enough to need them |
| Barrel exports (`index.ts` re-exporting) | Library-minded; cares about public API surface |
| `any` usage in TypeScript | If rare: disciplined. If common: TypeScript as fancy JS |

### Go

| Signal | What It Means |
|--------|---------------|
| `cmd/` directory | Standard Go project layout; each subdir is a binary |
| `internal/` directory | Code not importable by external packages |
| `pkg/` directory | Public library code |
| `go.sum` is large | Many dependencies |
| Generics usage (type parameters) | Modern Go (1.18+) |
| `*_test.go` files next to source | Table-driven tests are idiomatic |

### Python

| Signal | What It Means |
|--------|---------------|
| `pyproject.toml` | Modern Python packaging (PEP 621) |
| `setup.py` + `setup.cfg` | Traditional Python packaging |
| `mypy.ini` / `pyproject.toml [tool.mypy]` | Type checking configured |
| `pytest.ini` / `conftest.py` | pytest used for testing |
| `__init__.py` in every dir | Traditional package structure |
| No `__init__.py` (PEP 420) | Namespace packages, modern approach |
| `Django` in deps | Web framework; check `settings.py` and `urls.py` |
| `FastAPI` in deps | Async API; check for `APIRouter` usage |
| `requirements/` with multiple files | Environment-separated deps (dev, prod, test) |

### Rust

| Signal | What It Means |
|--------|---------------|
| `Cargo.toml` `[features]` section | Feature flags for conditional compilation |
| `Cargo.lock` committed | Application (not library) — reproducible builds |
| `mod.rs` files | Traditional module structure |
| `src/lib.rs` exists | Library crate; check public API |
| `src/main.rs` + `src/lib.rs` | Binary + library in same crate |
| `unsafe` usage | If present: performance-critical or FFI code |

---

## Code Quality Signals

### Positive Signals

| Signal | What It Suggests |
|--------|-----------------|
| Consistent naming across files | Team has conventions, likely linted |
| Short files (under 300 lines) | Good modularity |
| Configuration over code | Mature engineering culture |
| Error messages are specific | Ops-minded team |
| README has a quickstart that works | Project cares about new contributors |
| Commit messages follow a convention | Team has process |
| Dependency count is reasonable | Conscious dependency management |
| Test files near source files | Colocation makes tests discoverable |

### Warning Signals

| Signal | What It Suggests |
|--------|-----------------|
| Single file over 1000 lines | Needs decomposition |
| Commented-out code blocks | Unconfident team, or unfinished cleanup |
| `TODO` / `FIXME` / `HACK` > 20 | Accumulated tech debt |
| `console.log` / `print()` in production paths | Missing logging strategy |
| `any` / `as` casts everywhere (TypeScript) | Type safety is aspirational, not actual |
| Deep relative imports (`../../../..`) | Poor module boundary design |
| Circular imports | Architectural problem |
| No tests | Either prototype, or team doesn't prioritize quality |
| No CI config | Manual verification; inconsistent quality |
| `.env` committed to git | Security incident waiting to happen |

---

## When Things Go Wrong: Troubleshooting Reading

### "I can't find where execution starts"
- Check `package.json` → `"main"`, `"scripts"` → `"start"`, `"dev"`
- Check `Dockerfile` → `CMD`, `ENTRYPOINT`
- Check CI config → what command does CI run?
- For Go: grep for `func main()`
- For Python: grep for `if __name__`

### "The code doesn't match any known pattern"
- Some projects are genuinely unconventional
- Describe what you see without forcing a label
- The architecture "is what it is" — document the actual structure

### "There are no tests"
- Distinguish: "no tests exist" vs "tests exist but aren't discoverable"
- Check CI config — sometimes tests are in a separate repo
- Report honestly: "This project has no visible test suite"

### "The repo is too big to analyze fully"
- Focus on the subset that matters: entry point → most-imported modules → config
- Report: "This is a high-level analysis. Ask about specific areas for deeper dives."
