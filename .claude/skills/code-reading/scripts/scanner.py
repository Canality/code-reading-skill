"""File system scanner for code-reading-skill.

Scans a project directory and produces structured data about:
- Tech stack (language, framework, package manager)
- Project type classification
- Directory structure (top-level with file counts)
- Entry points found
- Architecture pattern match
- Test infrastructure
- CI/CD configuration
"""

import json
import os
import sys
from pathlib import Path

CONFIG_FINGERPRINTS = {
    "package.json": "javascript/typescript",
    "go.mod": "go",
    "Cargo.toml": "rust",
    "requirements.txt": "python",
    "pyproject.toml": "python",
    "setup.py": "python",
    "setup.cfg": "python",
    "pom.xml": "java/kotlin",
    "build.gradle": "java/kotlin",
    "build.gradle.kts": "kotlin",
    "settings.gradle": "java/kotlin",
    "Gemfile": "ruby",
    "composer.json": "php",
    "CMakeLists.txt": "c/c++",
    "Makefile": "c/c++",
    "mix.exs": "elixir",
    "pubspec.yaml": "dart/flutter",
    ".csproj": "csharp/.net",
    ".sln": "csharp/.net",
    "deno.json": "deno",
    "deno.jsonc": "deno",
}

FRAMEWORK_INDICATORS = {
    "react": ["react", "react-dom"],
    "vue": ["vue"],
    "next": ["next"],
    "nuxt": ["nuxt"],
    "svelte": ["svelte"],
    "angular": ["@angular/core"],
    "express": ["express"],
    "fastify": ["fastify"],
    "koa": ["koa"],
    "nestjs": ["@nestjs/core"],
    "django": ["django"],
    "fastapi": ["fastapi"],
    "flask": ["flask"],
    "rails": ["rails"],
    "spring": ["spring-boot"],
    "laravel": ["laravel/framework"],
    "flutter": ["flutter"],
    "phoenix": ["phoenix"],
}

ARCH_PATTERN_SIGNATURES = {
    "mvc": ["models", "views", "controllers"],
    "layered-api": ["routes", "handlers", "services", "middleware"],
    "component-spa": ["components", "pages", "hooks"],
    "clean-architecture": ["domain", "application", "infrastructure"],
    "hexagonal": ["domain", "ports", "adapters"],
    "go-standard": ["cmd", "internal", "pkg"],
    "feature-based": ["features", "modules"],
    "monorepo": ["packages", "apps"],
    "microservices": [],  # detected by multiple Dockerfiles
}

TEST_GLOBS = [
    "**/*.test.*", "**/*.spec.*", "**/*_test.*", "**/test_*.py",
    "**/__tests__/**", "**/tests/**", "**/test/**",
]

CI_GLOBS = [
    ".github/workflows/*.yml", ".github/workflows/*.yaml",
    ".gitlab-ci.yml", "Jenkinsfile", "azure-pipelines.yml",
    ".circleci/config.yml", "bitbucket-pipelines.yml",
]

ENTRY_POINT_NAMES = [
    "index.ts", "index.js", "index.tsx", "index.jsx",
    "main.ts", "main.js", "main.go", "main.py", "main.rs", "main.dart",
    "app.ts", "app.js", "app.py", "App.tsx", "App.jsx",
    "server.ts", "server.js",
    "manage.py", "cli.py", "__main__.py",
    "Program.cs", "Startup.cs",
    "Application.java", "Application.kt",
    "config.ru", "bin/rails",
    "public/index.php", "web/index.php",
    "lib/main.dart",
]


def scan(root_path: str) -> dict:
    """Scan a project directory and return structured analysis data."""
    root = Path(root_path).resolve()
    if not root.exists():
        return {"error": f"Path does not exist: {root_path}"}
    if not root.is_dir():
        return {"error": f"Path is not a directory: {root_path}"}

    result = {
        "project_root": str(root),
        "project_name": root.name,
        "tech_stack": _detect_tech_stack(root),
        "project_type": None,
        "architecture_pattern": None,
        "directories": _map_directories(root),
        "entry_points": _find_entry_points(root),
        "test_files": _find_files_by_globs(root, TEST_GLOBS),
        "ci_files": _find_files_by_globs(root, CI_GLOBS),
        "file_count": _count_files(root, max_depth=3),
        "warnings": [],
    }

    result["project_type"] = _classify_project(root, result)
    result["architecture_pattern"] = _match_architecture(root, result)
    _check_warnings(root, result)

    return result


def _detect_tech_stack(root: Path) -> dict:
    stack = {
        "languages": [],
        "frameworks": [],
        "config_files_found": [],
        "package_manager": None,
    }

    for config_file, language in CONFIG_FINGERPRINTS.items():
        config_path = root / config_file
        if config_path.exists():
            stack["config_files_found"].append(config_file)
            if language not in stack["languages"]:
                stack["languages"].append(language)

    # Detect TypeScript specifically
    if (root / "tsconfig.json").exists():
        if "javascript/typescript" in stack["languages"]:
            stack["languages"].remove("javascript/typescript")
            stack["languages"].append("typescript")

    # Detect frameworks from package.json
    pkg_json = root / "package.json"
    if pkg_json.exists():
        try:
            pkg = json.loads(pkg_json.read_text(encoding="utf-8"))
            all_deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})}
            for framework, markers in FRAMEWORK_INDICATORS.items():
                if any(m in all_deps for m in markers):
                    stack["frameworks"].append(framework)
        except (json.JSONDecodeError, UnicodeDecodeError):
            pass

    # Detect package manager
    if (root / "pnpm-lock.yaml").exists():
        stack["package_manager"] = "pnpm"
    elif (root / "yarn.lock").exists():
        stack["package_manager"] = "yarn"
    elif (root / "package-lock.json").exists():
        stack["package_manager"] = "npm"
    elif (root / "bun.lockb").exists():
        stack["package_manager"] = "bun"
    elif (root / "go.sum").exists():
        stack["package_manager"] = "go modules"
    elif (root / "Cargo.lock").exists():
        stack["package_manager"] = "cargo"
    elif (root / "Gemfile.lock").exists():
        stack["package_manager"] = "bundler"
    elif (root / "composer.lock").exists():
        stack["package_manager"] = "composer"

    return stack


def _classify_project(root: Path, scan_result: dict) -> str:
    dirs = scan_result["directories"]
    dir_names = {d["name"] for d in dirs}
    frameworks = scan_result["tech_stack"]["frameworks"]
    languages = scan_result["tech_stack"]["languages"]

    # Check monorepo
    if (root / "pnpm-workspace.yaml").exists() or (root / "lerna.json").exists() or \
       (root / "nx.json").exists() or (root / "turbo.json").exists():
        return "monorepo"

    # Check mobile
    if (root / "ios").exists() or (root / "android").exists():
        if "flutter" in frameworks:
            return "mobile (Flutter)"
        return "mobile (React Native)"

    # Check game
    if (root / "Assets").exists() or (root / "Scenes").exists():
        return "game"

    # Check desktop
    if (root / "electron").exists() or (root / "src-tauri").exists():
        return "desktop"

    # Check static site / docs
    if "content" in dir_names and "layouts" in dir_names:
        return "static-site"

    # Check infrastructure
    if (root / "terraform").exists() or (root / "kubernetes").exists() or \
       (root / "helm").exists() or (root / "pulumi").exists():
        return "infrastructure"

    # Check data pipeline
    if (root / "dbt").exists() or (root / "airflow").exists() or \
       (root / "pipelines").exists() or (root / "dags").exists():
        return "data-pipeline"

    # Check CLI
    if "src/commands" in [d.get("path", "") for d in dirs] or \
       (root / "bin").exists() and not (root / "public").exists():
        return "cli"

    # Frontend SPA check
    frontend_signals = {"components", "pages", "hooks"} & dir_names
    if frontend_signals:
        backend_signals = {"controllers", "routes", "handlers", "models", "services"} & dir_names
        if backend_signals:
            return "fullstack"
        return "web-frontend"

    # Backend API check
    backend_signals = {"controllers", "routes", "handlers"} & dir_names
    if backend_signals:
        return "web-backend"

    # Library check
    if "lib" in dir_names or ("src" in dir_names and not backend_signals and not frontend_signals):
        return "library"

    return "unknown"


def _match_architecture(root: Path, scan_result: dict) -> list:
    dir_names = {d["name"] for d in scan_result["directories"]}
    matches = []

    for pattern, required_dirs in ARCH_PATTERN_SIGNATURES.items():
        if required_dirs and set(required_dirs).issubset(dir_names):
            matches.append(pattern)

    # Special case: microservices (multiple services with own structure)
    service_dirs = [d for d in scan_result["directories"]
                    if (root / d["name"] / "Dockerfile").exists() or
                       (root / d["name"] / "go.mod").exists() or
                       (root / d["name"] / "package.json").exists()]
    if len(service_dirs) >= 3:
        matches.append("microservices")

    return matches if matches else ["none"]


def _map_directories(root: Path) -> list:
    dirs = []
    try:
        for entry in sorted(root.iterdir()):
            if entry.is_dir() and not entry.name.startswith(".") and \
               entry.name not in ("node_modules", "__pycache__", "vendor", "target", ".git"):
                file_count = sum(1 for _ in entry.rglob("*") if _.is_file())
                subdirs = [d.name for d in entry.iterdir() if d.is_dir()
                          and not d.name.startswith(".")
                          and d.name not in ("node_modules", "__pycache__")][:8]
                dirs.append({
                    "name": entry.name,
                    "path": str(entry.relative_to(root)),
                    "file_count": min(file_count, 9999),  # cap for performance
                    "subdirs": subdirs,
                })
    except PermissionError:
        pass
    return dirs


def _find_entry_points(root: Path) -> list:
    found = []
    for pattern in ENTRY_POINT_NAMES:
        matches = list(root.glob(f"**/{pattern}"))
        for m in matches[:3]:  # max 3 matches per pattern
            if not any(skip in str(m) for skip in
                      ("node_modules", "__pycache__", "vendor", ".git", "dist", "build", "target")):
                rel = m.relative_to(root)
                if str(rel) not in found:
                    found.append(str(rel))
    return found[:15]  # cap at 15 entry points


def _find_files_by_globs(root: Path, globs: list) -> list:
    found = []
    for pattern in globs:
        matches = list(root.glob(pattern))
        for m in matches[:5]:
            if "node_modules" not in str(m) and "__pycache__" not in str(m):
                rel = m.relative_to(root)
                if str(rel) not in found:
                    found.append(str(rel))
    return found[:30]


def _count_files(root: Path, max_depth: int = 3) -> int:
    count = 0
    for entry in root.rglob("*"):
        if entry.is_file() and "node_modules" not in str(entry) and \
           "__pycache__" not in str(entry) and ".git" not in str(entry):
            count += 1
            if count > 9999:
                return 9999
    return count


def _check_warnings(root: Path, result: dict):
    test_count = len(result["test_files"])
    ci_count = len(result["ci_files"])

    if test_count == 0:
        result["warnings"].append("No test files detected")
    if ci_count == 0:
        result["warnings"].append("No CI/CD configuration detected")
    if result["project_type"] == "unknown":
        result["warnings"].append("Could not classify project type")

    # Check for .env committed
    env_file = root / ".env"
    if env_file.exists():
        result["warnings"].append(".env file found in project root — potential secret exposure")


def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Usage: python scanner.py <project_path>"}))
        sys.exit(1)

    path = sys.argv[1]
    result = scan(path)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
