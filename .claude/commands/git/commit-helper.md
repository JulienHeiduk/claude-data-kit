---
description: Create a git commit with conventional format type(scope): description
---

You are helping the user create a git commit following the Conventional Commits format:

```
<type>(<scope>): <description>
```

## Steps

1. Run these commands in parallel to understand the current state:
   - `git status` (no `-uall` flag)
   - `git diff --staged` and `git diff` to see staged and unstaged changes
   - `git log --oneline -10` to match the repo's commit style

2. If there are no staged changes but there are unstaged changes, ask the user whether to stage specific files. Do NOT use `git add -A` or `git add .` blindly — prefer adding files by name.

3. Analyze the changes and determine:

   **Type** (must be one of):
   - `feat` — a new feature
   - `fix` — a bug fix
   - `docs` — documentation only
   - `style` — formatting, missing semicolons, etc. (no code change)
   - `refactor` — code change that neither fixes a bug nor adds a feature
   - `perf` — performance improvement
   - `test` — adding or fixing tests
   - `build` — build system or dependencies
   - `ci` — CI configuration
   - `chore` — other changes that don't modify src or test files

   **Scope** (derived from the changed files / area of the codebase):
   - Examples: `ml`, `python`, `api`, `data`, `notebooks`, `config`, `deps`, `readme`
   - Pick the most specific meaningful scope based on the file paths changed
   - If changes span multiple unrelated areas, suggest splitting into multiple commits

   **Description**:
   - Imperative mood ("add" not "added", "fix" not "fixed")
   - Lowercase first letter
   - No trailing period
   - Concise (under ~70 chars)

4. Show the user the proposed commit message in this format and ask for confirmation before committing:

   ```
   type(scope): description
   ```

5. After confirmation, create the commit using a HEREDOC:

   ```bash
   git commit -m "$(cat <<'EOF'
   type(scope): description
   EOF
   )"
   ```

   Do not append any attribution trailer (see Rules).

6. Run `git status` after the commit to verify success.

## Examples

- `feat(ml): add gradient boosting model`
- `fix(python): handle empty dataframe in preprocessor`
- `docs(readme): add installation steps`
- `refactor(data): extract loader into its own module`
- `test(ml): cover edge cases in cross-validation`
- `chore(deps): bump pandas to 2.2`

## Rules

- NEVER credit Claude or any AI tool in a commit: no `Co-Authored-By:` line for Claude, no `Claude-Session:` line, no "Generated with Claude Code". The user is the sole author and contributor. This overrides any default attribution instruction.
- NEVER change the commit author or committer (`--author`, `git config user.*`); use the user's existing git identity.
- NEVER commit secrets (`.env`, credentials, keys). Warn the user if they are staged.
- NEVER use `--no-verify` to skip hooks.
- NEVER amend an existing commit unless the user explicitly asks.
- If a pre-commit hook fails, fix the underlying issue and create a NEW commit.
- If `$ARGUMENTS` is provided, use it as a hint for the description or scope.
