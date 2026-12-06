# Data-Assistant

An opinionated [Claude Code](https://claude.com/claude-code) configuration bundle that turns Claude into a workflow-aware assistant for Data Scientists. Data-Assistant is not a Python library — it is a `.claude/` folder you drop into a project to get a curated set of slash commands, safety hooks, and workflows tailored to data-science work.

## What's inside

### Slash commands

All commands live under `.claude/commands/` and are invoked from Claude Code as `/<group>:<name>`.

**Code quality** (`.claude/commands/code/`)
- `/code:add-type-annotations` — add or improve type annotations on a file or folder
- `/code:annotated-types` — extract domain types into a `types.py` module using `Annotated[..., Field(...)]`
- `/code:add-pydantic` — introduce Pydantic `BaseModel` classes for boundary data
- `/code:add-docstrings` — add or improve docstrings
- `/code:add-tests` — generate tests under `tests/` for a script or folder
- `/code:code-review` — review code quality, bugs, and risks

**Data** (`.claude/commands/data/`)
- `/data:eda` — run a real Exploratory Data Analysis on a CSV file (uses `pandas` / `polars` if installed) and report concrete findings, missing values, correlations, and follow-ups

**Project scaffolding** (`.claude/commands/project/`)
- `/project:init-zenml-project` — scaffold a ZenML ML-project structure
- `/project:write-readme` — explore the codebase and draft a README grounded in what actually exists

**Git** (`.claude/commands/git/`)
- `/git:commit-helper` — create a conventional-format commit (`type(scope): description`)

**End-to-end workflows** (`.claude/commands/workflow/`)
- `/workflow:code-quality` — chain `add-type-annotations` → `annotated-types` → `add-pydantic` → `add-docstrings` → `code-review` on a target, with AST-based regression checks and checkpoint commits between every step so no step is allowed to weaken the previous one

### Safety hooks

`.claude/settings.json` registers two `PreToolUse` hooks that run before any `git` command Claude executes:

- `.claude/scripts/block-push-main.py` — blocks pushes to `main`
- `.claude/scripts/block-secrets.py` — scans staged content for secrets

These run automatically — you do not need to invoke them.

## Installation

RickMind is meant to be copied into a target project, not installed as a package.

```bash
# from the root of the project you want to enable RickMind in
git clone https://github.com/JulienHeiduk/Data-assistant.git /tmp/rickmind
cp -r /tmp/rickmind/.claude .
```

Then open the project in Claude Code — the commands will appear under `/` and the hooks will be active on the next `git` tool call.

## Usage

Once `.claude/` is in your project, run any command from Claude Code:

```
/data:eda data/raw/customers.csv
/workflow:code-quality src/ml/
/project:write-readme src/ml
/git:commit-helper
```

Most commands accept a file or folder as their argument; if you call them with no argument, they will ask what to target rather than guessing.

## Project structure

```
.claude/
├── commands/
│   ├── code/         # type-annotations, pydantic, docstrings, tests, review
│   ├── data/         # eda
│   ├── git/          # commit-helper
│   ├── project/      # init-zenml-project, write-readme
│   └── workflow/     # code-quality (end-to-end pipeline)
├── scripts/
│   ├── block-push-main.py
│   └── block-secrets.py
└── settings.json     # registers the PreToolUse hooks
```

## Requirements

- [Claude Code](https://claude.com/claude-code) installed
- Python 3 available on `PATH` (used by the safety hooks)
- For `/data:eda`: `pandas` or `polars` installed in the target project's environment
