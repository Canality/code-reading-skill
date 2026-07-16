# Code Reading Report: {{PROJECT_NAME}}

> Generated: {{DATE}} | Analyzer: code-reading-skill v0.1.0

---

## Q1: What is this project?

### One-Line Summary
{{ONE_LINE_SUMMARY}}

### Tech Stack
| Layer | Technology |
|-------|-----------|
| Language | {{LANGUAGE}} |
| Runtime/Framework | {{RUNTIME}} |
| Build Tool | {{BUILD_TOOL}} |
| Package Manager | {{PACKAGE_MANAGER}} |
| Test Framework | {{TEST_FRAMEWORK}} |
| CI/CD | {{CI_CD}} |

---

## Q2: What does each directory do?

### Directory Map (annotated with responsibilities)
```
{{DIRECTORY_TREE_WITH_WHY_ANNOTATIONS}}
```

### Architecture Pattern
{{ARCHITECTURE_PATTERN}} — {{WHY_THIS_PATTERN}}

---

## Q3: What are the core concepts, and why are they designed this way?

### Key Abstractions

#### {{CONCEPT_1}}
- **What it is**: {{PLAIN_LANGUAGE_EXPLANATION}}
- **What problem it solves**: {{PROBLEM_IT_SOLVES}}
- **Concrete example**:
  ```
  {{CODE_SNIPPET_SHOWING_CONCEPT_IN_ACTION}}
  ```

#### {{CONCEPT_2}}
- **What it is**: {{PLAIN_LANGUAGE_EXPLANATION}}
- **What problem it solves**: {{PROBLEM_IT_SOLVES}}
- **Concrete example**:
  ```
  {{CODE_SNIPPET_SHOWING_CONCEPT_IN_ACTION}}
  ```

---

## Q4: Why does each key file exist? What breaks without it?

| File | Role | If Deleted... |
|------|------|---------------|
| {{FILE_PATH}} | {{RESPONSIBILITY}} | {{CONSEQUENCE_OF_DELETION}} |
| {{FILE_PATH}} | {{RESPONSIBILITY}} | {{CONSEQUENCE_OF_DELETION}} |

---

## Q5: Where does the data come from?

### File Classification

| Type | Files | Explanation |
|------|-------|-------------|
| Static Reference | {{FILES}} | Textbook/example — teaches structure, not live data |
| Dynamic Data | {{FILES}} | Engine input — searched/scanned at runtime |
| Generated Output | {{FILES}} | Produced by scripts, not edited directly |
| Executable | {{FILES}} | Scripts that process data or produce output |

### Data Flow
```
{{DATA_SOURCE}} → {{PROCESSING}} → {{OUTPUT}}
```

---

## Q6: Who tells who to do what?

### Control Flow
```
{{CONTROL_FLOW_DIAGRAM}}
```

### Instruction Sources
| File | Role | Tells Who | To Do What |
|------|------|-----------|------------|
| {{FILE}} | {{ROLE}} | {{TARGET}} | {{COMMAND}} |

---

## Q7: What are the related components, and what are their boundaries?

### Ecosystem Map
```
{{ECOSYSTEM_MAP_WITH_BOUNDARIES}}
```

### Component Responsibility Boundaries
| Component | Input | Output | Depends On | Depended By |
|-----------|-------|--------|------------|-------------|
| {{COMPONENT}} | {{INPUT}} | {{OUTPUT}} | {{DEPS}} | {{DEPENDENTS}} |

---

## Quality Assessment

### Tests
| Metric | Status |
|--------|--------|
| Test framework | {{TEST_FRAMEWORK}} |
| Test location | {{TEST_DIR}} |
| CI runs tests | {{CI_TESTS}} |

### CI/CD
{{CI_CD_ANALYSIS}}

### Code Conventions
{{CODE_CONVENTIONS}}

### Security
{{SECURITY_NOTES}}

---

## Suggested Reading Path (for learning this project)

1. Start with `{{ENTRY_POINT}}` — {{WHY_START_HERE}}
2. Then read `{{NEXT_FILE}}` — {{WHY_NEXT}}
3. Then read `{{NEXT_FILE}}` — {{WHY_NEXT}}
4. ...
