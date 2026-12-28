# claude-data-kit

A Claude Code toolkit for Data Scientists: slash commands for EDA, code quality, ZenML project scaffolding, git workflows and tutorial publishing, plus safety hooks that block pushes to `main` and commits that contain secrets.

This repo is a `.claude/` configuration bundle, not a Python package. There is nothing to `pip install`.

## Installation

Copy the `.claude/` folder into the root of the project where you use Claude Code:

```bash
git clone https://github.com/JulienHeiduk/claude-data-kit.git
cp -r claude-data-kit/.claude /path/to/your-project/
```

If your project already has a `.claude/settings.json`, merge the `hooks` section by hand instead of overwriting the file.

Requirements:
- [Claude Code](https://claude.com/claude-code)
- `python` on your `PATH` (the hooks are Python scripts with no dependencies)
- [`gh`](https://cli.github.com/), authenticated, for `/git:pr-helper` and issue lookups in `/git:branch-helper`, and the `/tutorial` commands

## Commands

Commands are grouped by folder and called as `/<folder>:<command> [arguments]`.

### Data

| Command | What it does |
|---|---|
| `/data:eda <file.csv> [target=<col>]` | Runs an exploratory data analysis on a CSV with pandas (or polars) and reports structure, missing values, distributions, correlations and target insights. Can also save it as a notebook in `notebooks/`. |

### Code quality

Each command takes a single file or a folder as its argument.

| Command | What it does |
|---|---|
| `/code:add-type-annotations` | Adds or improves type annotations. |
| `/code:annotated-types` | Moves domain types into a `types.py` module using `Annotated` + pydantic `Field`. |
| `/code:add-pydantic` | Introduces Pydantic models for configs and boundary data. |
| `/code:add-docstrings` | Adds or improves docstrings. |
| `/code:add-tests` | Generates tests in `tests/` (pytest by default). |
| `/code:code-review` | Reviews code for bugs, risks and quality issues. Read-only. |
| `/workflow:code-quality` | Runs the five steps in order (annotations → annotated types → pydantic → docstrings → review), checking after each step that nothing from the previous steps was lost. |

### Project

| Command | What it does |
|---|---|
| `/project:init-zenml-project [folder]` | Creates a ZenML project layout: `pipelines/`, `steps/`, `configs/`, `data/`, `models/`, `notebooks/`, `tests/`, `run.py`. |
| `/project:write-readme [folder]` | Explores the code and writes a README for the repo or a single folder. |

### Git

| Command | What it does |
|---|---|
| `/git:branch-helper [description or #issue]` | Suggests a `type/short-description` branch name and creates the branch locally. |
| `/git:commit-helper [hint]` | Writes a Conventional Commits message (`type(scope): description`) and commits after you confirm. |
| `/git:pr-helper [base] [draft]` | Writes a PR title and description from all commits on the branch, pushes it, and opens or updates the PR with `gh`. |

Typical flow: `/git:branch-helper` → `/git:commit-helper` → `/git:pr-helper`.

### Tutorial publishing

| Command | What it does |
|---|---|
| `/tutorial:draft <tutorial folder>` | Writes the LinkedIn post, X thread and blog article in `<tutorial>/publication/`, checks them, and opens a PR with the `publish` label. |
| `/tutorial:publish [PR number]` | After the merge, schedules the posts in Buffer word for word and opens the article PR on the `jheiduk.com` blog repo. |

Typical flow: `/tutorial:draft` → review and merge the PR (this approves the texts) → `/tutorial:publish`.

The file format and writing rules are in `.claude/references/social.md`. `/tutorial:publish` needs the Buffer connector, with one LinkedIn and one X profile. The tutorial repo must be public for Buffer to fetch the image.

## Safety hooks

`.claude/settings.json` registers two `PreToolUse` hooks that run before any `git` command Claude executes:

| Hook | Blocks | Override |
|---|---|---|
| `block-push-main.py` | Pushes to `main` or `master`, including force pushes (`+main`) and full refs (`refs/heads/main`). | Prefix the command with `ALLOW_PUSH_MAIN=1` |
| `block-secrets.py` | Commits whose changes contain likely secrets (AWS, Google, GitHub and Slack keys, private keys, JWTs, `password = "..."`-style values) or that add a `.env` file. `.env.example` is allowed. | Prefix the command with `SKIP_SECRETS_CHECK=1` |

## Project structure

```
.claude/
├── commands/
│   ├── code/       # type annotations, pydantic, docstrings, tests, review
│   ├── data/       # EDA
│   ├── git/        # branch, commit and PR helpers
│   ├── project/    # ZenML scaffolding, README writer
│   ├── tutorial/   # draft and publish tutorial posts and articles
│   └── workflow/   # full code-quality pipeline
├── references/     # formats and writing rules used by commands
├── scripts/        # hook scripts, publication checker
└── settings.json   # hook registration
```
