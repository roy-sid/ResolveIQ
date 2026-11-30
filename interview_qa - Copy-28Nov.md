# INTERVIEW_QA — ResolveIQ

## Knowledge Status Legend

- **Learned:** Concept has been studied.
- **Understood:** Conceptual understanding has been demonstrated through answers.
- **Implemented:** Actual code or test output demonstrates practical implementation.

---

# 1. Git and GitHub Fundamentals

**Status:** Learned

## 1.1 Version Control

### Theory

- Version control is a system for tracking changes to files over time.
- Allows developers to inspect previous versions, compare changes and recover from mistakes.
- Supports collaboration by maintaining a history of changes.
- Git is a distributed version control system.

### Interview Questions and Answers

**Q1. What is version control?**

- Version control is a system that records changes made to files over time.
- It allows developers to track modifications, restore earlier versions and collaborate on the same codebase.
- Examples include Git, Subversion (SVN) and Mercurial.

**Q2. Why is version control important in software development?**

- Maintains a history of code changes.
- Helps identify when and why a bug was introduced.
- Allows developers to work on separate features without interfering with each other.
- Supports collaboration and code review.
- Makes it possible to revert unwanted changes.

**Q3. What makes Git a distributed version control system?**

- Every developer has a local copy of the repository, including its commit history.
- Most version-control operations can be performed locally without connecting to a remote server.
- Developers can commit changes locally and synchronise them with a remote repository later.
- This differs from centralised systems where the central server plays a more direct role in maintaining repository history.

### Interview Tips

- Explain version history, collaboration and recovery.
- Distinguish distributed version control from centralised version control.
- Remember that Git is the version control system; GitHub is not.

---

## 1.2 Git vs GitHub

### Theory

- Git is the version control tool.
- GitHub is a hosting and collaboration platform for Git repositories.
- Git can operate locally without GitHub.
- GitHub provides remote repository hosting, pull requests, issue tracking and collaboration features.

### Interview Questions and Answers

**Q1. What is the difference between Git and GitHub?**

- Git is a distributed version control system used to track code changes.
- GitHub is a cloud-based platform that hosts Git repositories.
- Git handles version control; GitHub provides hosting and collaboration capabilities.
- Git can be used without GitHub.

**Q2. Can Git be used without GitHub?**

- Yes.
- Git works entirely on a local machine.
- Developers can initialise repositories, create commits, create branches and inspect history without an internet connection.
- GitHub is only needed when remote hosting or its collaboration features are required.

**Q3. What is a remote repository?**

- A remote repository is a version of a Git repository hosted somewhere other than the local machine.
- It allows developers to share and synchronise commits.
- GitHub, GitLab and Bitbucket are examples of platforms that host remote repositories.
- In ResolveIQ, our GitHub repository is configured as the remote named `origin`.

### Interview Tips

- Explain that Git and GitHub are complementary, not interchangeable.
- A remote repository does not necessarily have to be hosted on GitHub.

---

## 1.3 Git Architecture

### Theory

Understand the distinction between:

- **Working directory:** Current files being modified.
- **Staging area (index):** Changes selected for the next commit.
- **Local repository:** Stores committed project history.
- **Remote repository:** A repository hosted on a remote server such as GitHub.

### Typical Workflow

1. Modify files.
2. Stage selected changes using `git add`.
3. Create a commit using `git commit`.
4. Push commits to a remote repository using `git push`.

### Interview Questions and Answers

**Q1. What is the staging area?**

- The staging area is an intermediate area between the working directory and the local repository.
- It holds changes selected for inclusion in the next commit.
- It allows developers to decide exactly which modifications should be committed together.

**Q2. Why does Git have a staging area?**

- It provides control over what enters a commit.
- Developers can stage selected files or even selected parts of files.
- It allows unrelated changes to be separated into different commits.
- This helps maintain focused and meaningful commit history.

**Q3. What happens when you execute `git add`?**

- Git stages the selected file changes in its index.
- It prepares those changes for the next commit.
- It does not create a commit or upload anything to GitHub.
- The staged changes can be inspected using `git status` and `git diff --staged`.

**Q4. Does `git add` create a commit?**

- No.
- `git add` stages changes.
- `git commit` records the staged changes in the local repository.
- `git push` transfers committed changes to a remote repository.

### Interview Tips

- Explain that staging allows developers to select exactly which changes enter the next commit.
- Understand the distinction between the working directory, index and repository.
- Remember that Git does not require every modified file to be committed together.

---

## 1.4 Commits

### Theory

- A commit records a snapshot of the staged project changes.
- Each commit has a unique identifier (hash).
- Commit history allows developers to inspect project evolution.
- Commit messages should describe the purpose of the change.
- Git commits form a history connected through parent references.

### Useful Commands

```bash
git commit -m "Add database configuration"
git log
git diff
git diff --staged
```

### Interview Questions and Answers

**Q1. What is a commit?**

- A commit is a recorded snapshot of the repository at a particular point in time.
- It contains references to the project state and metadata such as author, timestamp, commit message and parent commit.
- Each commit has a unique hash identifier.
- Commits allow developers to track and revisit project history.

**Q2. Why should commits be small and meaningful?**

- They make changes easier to understand and review.
- Bugs can be traced to smaller sets of modifications.
- Individual changes can be reverted more safely.
- They make collaboration and code review easier.
- Commit messages communicate the purpose of each change.

**Q3. What is the difference between `git diff` and `git log`?**

- `git diff` shows differences between file states, commits or other Git references.
- `git log` displays the commit history.
- `git diff` helps inspect what changed.
- `git log` helps understand when and how changes were recorded.

**Additional distinction:**

- `git diff`: By default, compares working-tree changes against the index.
- `git diff --staged`: Compares staged changes against the current commit.
- `git log`: Displays committed history.

### Interview Tips

- Explain commits as meaningful checkpoints rather than arbitrary file uploads.
- A commit is local until pushed to a remote repository.
- Avoid vague messages such as `changes` or `updated code`.

---

## 1.5 Branches

### Theory

- A branch is a movable reference to a commit.
- Branches allow isolated development without directly modifying another branch's work.
- Changes can later be integrated through merging or rebasing.
- The default branch is commonly named `main`.

### Useful Commands

```bash
git branch
git switch -c feature-name
git switch main
git merge feature-name
```

### Interview Questions and Answers

**Q1. Why do developers use branches?**

- To develop features independently of the main codebase.
- To fix bugs without interrupting ongoing development.
- To experiment without immediately affecting stable code.
- To support parallel development and code review.
- To keep the main branch stable while changes are being developed.

**Q2. What happens when a branch is merged?**

- Git integrates the changes from one branch into another.
- Depending on the commit history, Git may perform a fast-forward merge or create a merge commit.
- If changes affect the same parts of files incompatibly, Git may report merge conflicts.
- The developer must resolve conflicts before completing the merge.

**Q3. What is a merge conflict?**

- A merge conflict occurs when Git cannot automatically determine how to combine changes.
- This commonly happens when different branches modify overlapping parts of the same file.
- Git marks the conflicting sections.
- Developers inspect the changes, decide the correct combined result, remove conflict markers and complete the merge.

### Interview Tips

- Use an example such as implementing database integration in a separate feature branch.
- Understand the difference between merging and rebasing.
- A branch does not automatically create a separate copy of the entire project; it is a reference to a commit.
- A merge conflict is not necessarily an error in the code. It is a situation requiring human resolution.

---

## Quick Revision — Git Workflow

| Command | Purpose |
|---|---|
| `git init` | Initialise a repository |
| `git status` | Inspect repository state |
| `git add` | Stage changes |
| `git commit` | Record staged changes |
| `git log` | Inspect commit history |
| `git diff` | Inspect changes |
| `git branch` | List branches |
| `git switch` | Switch branches |
| `git merge` | Integrate branches |
| `git push` | Upload commits to a remote |
| `git pull` | Fetch and integrate remote changes |

**ResolveIQ practical reference:**

- Local repository: `D:\ResolveIQ`
- Default branch: `main`
- Remote name: `origin`
- Remote branch: `origin/main`
- Initial commit: `4af9178`

**Demonstrated knowledge:** Initial repository creation, staging, committing, remote configuration and pushing have been performed successfully. Conceptual understanding of the complete Git fundamentals section is still being assessed.

## 1.6 Local and Remote Repositories

### Theory

- Local repository exists on the developer's machine.
- Remote repository exists on a remote hosting service.
- `origin` is a commonly used name for the default remote.
- A remote URL identifies the hosted repository.

### Useful Commands

```bash
git remote -v
git push
git fetch
git pull
```

### Important Distinctions

- `git push`: Sends local commits to a remote.
- `git fetch`: Downloads remote updates without integrating them into the current branch.
- `git pull`: Fetches remote updates and integrates them into the current branch.

### Interview Questions and Answers

**Q1. What is `origin` in Git?**

- `origin` is the conventional default name assigned to a remote repository.
- It is an alias for the remote repository's URL.
- It is not a special Git keyword; developers can use other remote names.
- In ResolveIQ, `origin` points to the GitHub repository.

**Q2. What is the difference between `git fetch` and `git pull`?**

- `git fetch` downloads new commits and remote-tracking branch updates from the remote repository.
- It does not automatically integrate those changes into the current local branch.
- `git pull` performs a fetch followed by an integration step, typically a merge or rebase depending on configuration and options.
- Fetch is useful when developers want to inspect remote changes before integrating them.

**Example:**

```bash
git fetch origin
git log HEAD..origin/main --oneline
git pull
```

**Q3. What happens if local and remote branches diverge?**

- Divergence occurs when local and remote branches contain different commits that the other branch does not have.
- A simple fast-forward update is no longer possible.
- Git requires the histories to be integrated through a merge or rebase.
- A merge combines the histories and may create a merge commit.
- A rebase replays local commits on top of the updated remote branch.
- Conflicts may occur if changes cannot be automatically reconciled.

**Example:**

```bash
git fetch origin
git merge origin/main
```

Alternatively:

```bash
git fetch origin
git rebase origin/main
```

### Interview Tips

- Explain that `fetch` downloads information while `pull` also integrates it.
- Understand that `origin` is a configurable remote name, not a mandatory Git keyword.
- Never assume every `git pull` creates a merge commit; fast-forward and rebase behaviour are also possible.
- Understand merge and rebase before using them on shared branches.

---

## 1.7 Undoing Changes

### Theory

Understand the purpose and differences between:

- `git restore`: Discards or restores working-tree changes.
- `git reset`: Moves the current branch reference and can alter staging state.
- `git revert`: Creates a new commit that reverses an earlier commit.
- `git stash`: Temporarily stores uncommitted changes.

### Interview Questions and Answers

**Q1. What is the difference between `git restore`, `git reset` and `git revert`?**

- `git restore` is primarily used to restore file contents in the working tree or staging area.
- `git reset` moves the current branch reference to another commit and can modify the index and working tree depending on the selected mode.
- `git revert` creates a new commit that reverses the changes introduced by an earlier commit.
- They solve different problems and should not be treated as interchangeable.

**Q2. What are the different modes of `git reset`?**

- `--soft`: Moves HEAD to the specified commit but preserves changes in the staging area.
- `--mixed`: Moves HEAD and resets the staging area while preserving working-tree changes. This is the default.
- `--hard`: Moves HEAD and resets both the staging area and working tree, potentially discarding uncommitted changes.

**Example:**

```bash
git reset --soft HEAD~1
git reset --mixed HEAD~1
git reset --hard HEAD~1
```

**Q3. What is `git revert` and when should it be used?**

- `git revert` reverses the changes introduced by a previous commit.
- It creates a new commit instead of rewriting existing commit history.
- It is generally safer for reversing changes that have already been shared with others.
- It preserves the original commit history and records the reversal explicitly.

**Example:**

```bash
git revert <commit-hash>
```

**Q4. What is `git stash`?**

- `git stash` temporarily saves selected uncommitted changes.
- It allows developers to switch branches or work on something else without creating a commit.
- Stashed changes can later be reapplied.
- By default, it saves tracked-file changes; untracked files require additional options.

**Useful commands:**

```bash
git stash
git stash list
git stash apply
git stash pop
```

**Q5. What is the difference between `git stash apply` and `git stash pop`?**

- `git stash apply` reapplies the stashed changes but keeps the stash entry.
- `git stash pop` reapplies the changes and removes the stash entry if the application succeeds.

### Interview Tips

- Prefer `git revert` when reversing an already shared commit because it preserves history.
- Understand the destructive implications of `git reset --hard`.
- Do not force-push shared branches without understanding the consequences.
- Never use destructive commands without checking your working-tree state.

---

## 1.8 Pull Requests and Collaboration

### Theory

- A pull request proposes merging changes from one branch into another.
- Supports code review, discussion and automated checks.
- Helps teams review changes before integration.
- Pull requests are a collaboration feature provided by platforms such as GitHub, GitLab and Bitbucket.

### Interview Questions and Answers

**Q1. What is a pull request?**

- A pull request is a proposal to integrate changes from one branch into another.
- It allows developers to review code before merging.
- Team members can comment, suggest improvements and request changes.
- Automated CI checks can run against the proposed changes.
- Once approved and all required checks pass, the changes can be merged.

**Q2. Is a pull request the same as a merge?**

- No.
- A pull request is a review and collaboration mechanism.
- A merge is the actual integration of changes between branches.
- A pull request can be closed without merging.
- A merge can also happen directly through Git without using a pull request.

**Q3. Why is code review important?**

- Identifies bugs and logical errors before integration.
- Improves code readability and maintainability.
- Helps enforce coding standards and architectural consistency.
- Encourages knowledge sharing within the team.
- Can identify security and performance issues.
- Provides an opportunity to challenge design decisions.

### Interview Tips

- Explain the typical workflow: feature branch → push → pull request → review → approval → merge.
- Understand that pull requests are platform-level collaboration features, not a core Git command.
- Code review is not merely about finding syntax errors; it also evaluates design, maintainability and correctness.

---

## 1.9 Git Ignore (`.gitignore`)

**Status:** Learned

### Concept

- `.gitignore` specifies files and directories that Git should ignore when detecting untracked changes.
- Commonly used for environment files, secrets, virtual environments, cache files and private documentation.
- Helps prevent accidental commits of files that should not be part of the repository.

### Important Git Behaviour

- `.gitignore` primarily affects untracked files.
- It does not automatically stop Git from tracking files already committed or added to the repository.
- Adding an already tracked file to `.gitignore` does not remove it from Git history.

### Example: ResolveIQ

```gitignore
# Private development documentation
decisions.md
interview_qa.md

# Environment variables and secrets
.env
.env.*

# Python virtual environment
.venv/

# Python cache
__pycache__/
*.py[cod]
```

### Stop Tracking an Already Tracked File

Use `git rm --cached` to remove a file from Git's index while retaining the local copy:

```bash
git rm --cached decisions.md
git rm --cached interview_qa.md
```

Then commit the changes:

```bash
git commit -m "Stop tracking private documentation"
```

**Important:** This does not erase previously committed copies from Git history. If sensitive information was pushed, additional history cleanup and possibly credential rotation may be necessary.

### Interview Questions and Answers

**Q1. What is the purpose of `.gitignore`?**

- It specifies files and directories that Git should ignore when detecting untracked changes.
- Prevents accidental staging of generated files, environment files, secrets and local configuration.
- Keeps the repository clean by excluding files that should not be version-controlled.

**Q2. Does `.gitignore` remove already tracked files?**

- No.
- `.gitignore` does not automatically untrack files already present in Git's index.
- Such files must be explicitly removed from the index using `git rm --cached`.
- Their existing commits remain in Git history unless that history is separately rewritten.

**Q3. What is the difference between `git rm` and `git rm --cached`?**

- `git rm` removes a file from the working tree and stages its deletion from the repository.
- `git rm --cached` removes the file from Git's index but preserves the local working-tree copy.
- The latter is useful when a file should remain locally but should no longer be tracked.

**Q4. How would you stop tracking a file without deleting your local copy?**

- Add the filename to `.gitignore`.
- Execute `git rm --cached filename`.
- Commit the resulting index change.
- Verify that the file is ignored using `git check-ignore -v filename`.

**Q5. Does `.gitignore` remove a file from previous commits?**

- No.
- It only controls how Git treats matching untracked files.
- Previously committed content remains in repository history.
- Sensitive credentials that were pushed should be rotated immediately, and history cleanup may also be necessary.

### Interview Tips

- Explain the distinction between Git's working tree and index.
- `git rm --cached` removes the file from the index but preserves the working-tree copy.
- `.gitignore` is not a security mechanism.
- Never commit secrets in the first place; removing them from the latest commit does not necessarily remove them from repository history.
- Remember that `.gitignore` patterns can be affected by directory location, pattern syntax and negation rules.

## 1.10 Practical Git Workflow — ResolveIQ Initial Repository

**Status:** Implemented

### Actions performed

- Initialised a local Git repository using `git init`.
- Renamed the default branch to `main` using `git branch -M main`.
- Staged project files using `git add .`.
- Inspected staged changes using `git status`.
- Created the initial commit using `git commit`.
- Configured GitHub as the remote repository using `git remote add origin`.
- Pushed the local `main` branch using `git push -u origin main`.

### Important concepts demonstrated

- Git maintains local repository history independently of GitHub.
- Staging allows selective inclusion of changes in a commit.
- Commits record staged changes.
- Pushing transfers local commits to the remote repository.
- `origin` is the conventional name for the default remote.
- `-u` establishes upstream tracking for subsequent push and pull operations.

### Verified terminal evidence

- Git version: `2.46.0.windows.1`
- Initial commit: `4af9178`
- Branch: `main`
- Remote: `origin`
- Upstream: `origin/main`
- Initial push completed successfully.

### Interview questions

- Why does Git use a staging area?
- What is the difference between a local commit and a remote push?
- What does `origin` represent?
- What does `git push -u origin main` do?
- Does setting upstream prevent developers from creating other branches?

### Interview tips

- Explain the complete working-directory → staging-area → local-repository → remote-repository workflow.
- Distinguish the remote name from the branch name.
- Explain upstream tracking rather than describing `-u` as simply specifying the destination branch.

### Practical lesson

A successful push confirms that the commits were transferred to the configured remote. It does not independently verify that private files are correctly excluded; that requires checking `.gitignore` and Git's tracking state.
---

# 2. Python Engineering Fundamentals

## 2.1 Virtual Environments

**Status:** Learned

- A virtual environment provides an isolated Python environment for a project.
- Packages installed inside it are separated from other project environments.
- Prevents dependency conflicts between projects.
- Python provides the built-in `venv` module.

**Useful commands:**

```bash
python -m venv .venv
```

Windows activation:

```powershell
.venv\Scripts\Activate.ps1
```

Install packages within the activated environment:

```bash
pip install fastapi
```

**Interview questions:**

**Q1. Why do Python projects use virtual environments?**

- Isolate project-specific packages and dependencies.
- Prevent one project's dependency changes from affecting another.
- Allow different projects to use different versions of the same package.
- Make local development environments easier to manage.

**Q2. What problems occur when multiple projects share one global environment?**

- Version conflicts between projects.
- Upgrading a package for one project may break another.
- Uninstalling a package may affect unrelated projects.
- Difficult to reproduce the exact environment used by a project.

**Q3. Does a virtual environment contain a separate Python interpreter?**

- Usually, yes. It contains or references a Python interpreter specific to the environment.
- On Windows, the environment typically includes its own executable.
- Standard `venv` environments may use copies or symlinks depending on platform and configuration.
- It does not provide full operating-system isolation like a container.

**Interview tips:**

- Explain isolation and dependency conflicts.
- A virtual environment is not a container; it isolates Python packages but does not provide full operating-system isolation.

---

## 2.2 Python Modules and Packages

**Status:** Learned

- A module is a Python file containing code such as functions, classes and variables.
- A package organises related modules into a directory structure.
- `import` allows code to be reused across modules.
- `__init__.py` is traditionally used to mark package directories and can also execute package initialisation code.
- Modern Python also supports namespace packages without `__init__.py`.

**Example:**

```text
app/
    main.py
    services/
        __init__.py
        diagnosis.py
```

**Interview questions:**

**Q1. What is the difference between a module and a package?**

- Module: A single Python file containing code.
- Package: A way to organise related modules under a common namespace, usually in a directory.
- Example: `diagnosis.py` is a module; `services` can be a package containing it.

**Q2. Why do we split code across multiple modules?**

- Separation of responsibilities.
- Improved readability and maintainability.
- Easier testing and debugging.
- Reuse of code across different parts of the application.
- Reduced complexity in individual files.

**Q3. What is the purpose of `__init__.py`?**

- Traditionally marks a directory as a regular Python package.
- Can execute package initialisation code.
- Can expose selected objects at the package level.
- Modern Python also supports namespace packages without this file.

**Interview tips:**

- Relate code organisation to separation of responsibilities.
- Avoid circular imports and unnecessary abstraction.

---

## 2.3 Dependency Management

**Status:** Learned

**Definition:**

- The practice of declaring, installing, resolving, updating and controlling project dependencies and their versions.

**Why it matters:**

- Prevents unexpected dependency changes.
- Reduces version conflicts.
- Makes development environments more consistent.
- Helps reproduce application behaviour across machines.

**Important concepts:**

- Direct dependencies: Packages explicitly required by the project.
- Transitive dependencies: Packages required by other dependencies.
- Version constraints: Specify which package versions are acceptable.
- Dependency resolution: Determines compatible versions across the dependency tree.
- Lock files: Record resolved dependency versions for more reproducible installations.

**Tools and files:**

| Tool/file | Purpose |
|---|---|
| `pip` | Installs and manages Python packages |
| `requirements.txt` | Lists dependencies to install |
| `pyproject.toml` | Defines project metadata, dependencies and tool configuration |
| Lock file | Records resolved dependency versions |
| `venv` | Isolates project dependencies |

**Useful commands:**

```bash
pip install fastapi
pip install -r requirements.txt
pip freeze
pip show fastapi
```

**Important distinction:**

- `pip freeze` reports installed packages and versions in the active environment.
- A pinned requirements file does not automatically guarantee complete reproducibility in every situation.
- A proper lock file can capture the complete resolved dependency tree.
- Dependency compatibility still needs to be tested.

**Interview questions:**

**Q1. What is dependency management?**

- Declaring the external packages a project needs.
- Installing and resolving compatible versions.
- Controlling dependency updates.
- Managing direct and transitive dependencies.
- Helping developers reproduce consistent environments.

**Q2. What are transitive dependencies?**

- Dependencies required by another package rather than explicitly declared by the project.
- Example: ResolveIQ directly depends on FastAPI, while FastAPI depends on other packages.
- Those additional packages are transitive dependencies.

**Q3. Difference between `requirements.txt` and `pyproject.toml`?**

- `requirements.txt`: Commonly lists packages and version constraints for installation.
- `pyproject.toml`: Defines project metadata, dependencies, build configuration and tool settings.
- `pyproject.toml` is the broader standardised project configuration file.
- Both can be used in Python projects; their roles are related but not identical.

**Q4. Why are dependency versions pinned?**

- To avoid unexpected upgrades.
- To reduce compatibility issues.
- To make installations more predictable.
- To help reproduce bugs and development environments.
- Exact pins alone do not guarantee complete reproducibility unless the full dependency resolution is controlled.

**Q5. Does using a virtual environment guarantee reproducibility?**

- No.
- It isolates installed packages but does not automatically control their versions.
- Two virtual environments can contain different versions of the same dependencies.
- Reproducibility also requires dependency declarations, controlled resolution and testing.

**Interview tips:**

- Explain the relationship between isolation, dependency declaration and reproducibility.
- Avoid claiming that simply using `pip` guarantees identical environments.

---

## 2.4 Environment Variables and Configuration

**Status:** Learned

- Environment variables provide configuration to an application from outside its source code.
- Useful for database URLs, API keys, secret keys and environment-specific settings.
- Allow the same application code to run in different environments.
- Sensitive credentials should not be committed to Git.
- `.env` files are commonly used for local development.
- Production secrets should be supplied through the deployment platform's secret-management mechanism.

**Example variables:**

```text
DATABASE_URL=...
LLM_API_KEY=...
ENVIRONMENT=development
```

**Important practices:**

- Keep `.env` out of version control.
- Provide a `.env.example` with placeholder values.
- Validate required configuration at application startup.
- Never hardcode API keys or passwords in source code.

**Interview questions:**

**Q1. Why use environment variables?**

- Separate configuration from application source code.
- Supply environment-specific values without changing code.
- Keep credentials and secrets out of source files.
- Support different development, testing and production configurations.

**Q2. Why should secrets not be committed to Git?**

- Repository users may gain access to credentials.
- Public repositories expose committed secrets to anyone.
- Leaked credentials can enable unauthorised API calls or database access.
- Removing a secret from the latest commit does not necessarily remove it from Git history.
- If exposed, rotate or revoke the credential.

**Q3. Difference between `.env` and `.env.example`?**

- `.env`: Contains actual local configuration values, potentially including secrets.
- `.env.example`: Documents required variable names with placeholder or safe example values.
- `.env` should be ignored by Git.
- `.env.example` should generally be committed so developers know which configuration values are required.

**Q4. How should production secrets be managed?**

- Use the deployment platform's environment-variable or secret-management facility.
- Restrict access to authorised services and people.
- Avoid logging secret values.
- Rotate credentials when exposed or when required by policy.
- Never hardcode production secrets in source code.

**Interview tips:**

- Explain configuration separation and secret protection.
- Remember that environment variables are not automatically encrypted.

---

## 2.5 Modern Python Project and Dependency Management with uv

**Status:** Learned

### 1. `pyproject.toml`

- Standard configuration file for Python projects.
- Defines project metadata such as name, version and Python requirements.
- Declares direct project dependencies and optional dependency groups.
- Can configure development tools such as formatters, linters and test frameworks.
- Serves as a central project configuration file.

**Example:**

```toml
[project]
name = "resolveiq"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = [
    "fastapi",
    "sqlalchemy"
]
```

### 2. `uv.lock`

- Lockfile generated and maintained by uv.
- Records resolved dependency versions, including transitive dependencies.
- Contains resolution information needed for reproducible installations.
- Helps developers working on the same project install consistent dependency versions.
- Should generally be committed to version control for application projects.
- Must be updated when dependency declarations or resolutions change.

### 3. `.venv`

- Project-specific virtual environment.
- Contains the packages installed for the project.
- Isolates project dependencies from other Python projects.
- Should not be committed to Git.

### 4. uv

- Modern Python package and project manager.
- Can initialise projects, manage Python versions, create virtual environments, resolve dependencies and install packages.
- Supports lockfile-based dependency management.
- Provides an integrated workflow instead of requiring separate tools for common project-management operations.

### 5. How the Components Work Together

1. Declare project requirements in `pyproject.toml`.
2. uv resolves compatible package versions.
3. uv records the resolution in `uv.lock`.
4. uv creates or updates `.venv`.
5. `uv sync` installs the locked dependencies.
6. Another developer clones the repository and runs `uv sync` to reproduce the project's dependency environment.

### 6. Important Commands

```bash
uv init
uv add fastapi
uv add --dev pytest
uv lock
uv sync
uv run pytest
```

- `uv init`: Initialises a Python project.
- `uv add`: Adds a project dependency.
- `uv add --dev`: Adds a development dependency.
- `uv lock`: Updates the lockfile resolution.
- `uv sync`: Synchronises the environment with project dependencies and lockfile.
- `uv run`: Executes a command in the project environment.

### 7. Important Distinctions

| Component | Responsibility |
|---|---|
| `pyproject.toml` | Declares project requirements and configuration |
| `uv.lock` | Records resolved dependency versions |
| `.venv` | Contains installed project packages |
| `uv` | Manages the project and its dependencies |
| `pip` | Installs and manages Python packages |

- `pyproject.toml` and `requirements.txt` serve related but different purposes.
- `pyproject.toml` is a broader project configuration and packaging standard.
- `uv.lock` is not a substitute for `pyproject.toml`; they work together.
- A lockfile does not guarantee identical behaviour across every operating system or machine, but it significantly improves reproducibility.
- `uv sync` uses the lockfile to install the resolved dependency set.

### 8. Interview Questions

**Q1. What is the purpose of `pyproject.toml`?**

- Central project configuration file.
- Stores project metadata, such as name and version.
- Declares dependencies and Python version requirements.
- Supports configuration for development tools.
- Helps standardise Python project setup.

**Q2. How is `pyproject.toml` different from `requirements.txt`?**

- `pyproject.toml` describes the project and its dependency requirements, alongside other configuration.
- `requirements.txt` commonly provides a list of packages to install.
- `pyproject.toml` follows the Python packaging configuration standard.
- A project can use both, depending on its workflow.

**Q3. Why do we need a lockfile?**

- Records the resolved versions of dependencies, including transitive dependencies.
- Helps different developers install a consistent dependency set.
- Reduces unexpected changes caused by fresh dependency resolution.
- Improves reproducibility when used with the appropriate package manager.

**Q4. What are transitive dependencies?**

- Packages required by the dependencies explicitly declared by the project.
- Example: ResolveIQ declares FastAPI directly, but FastAPI itself requires other packages.
- Those additional packages are transitive dependencies.

**Q5. What happens when a developer runs `uv sync`?**

- Reads the project's dependency declarations from `pyproject.toml`.
- Uses `uv.lock` to determine the resolved dependency versions when the lockfile is up to date.
- Creates or updates the project virtual environment.
- Installs the required dependencies.
- Removes packages that are not part of the environment's selected dependency set, subject to the command's options.

**Q6. Why should `.venv` not be committed to Git?**

- It contains installed packages and environment-specific files.
- It can be large.
- It may contain platform-specific binaries and paths.
- Another developer can recreate it using the project configuration and lockfile.
- Commit the configuration and lockfile, not the virtual environment itself.

**Q7. Why should `uv.lock` be committed to Git?**

- It records the resolved dependency versions.
- Allows other developers and deployment environments to use the same resolution.
- Reduces unexpected dependency changes.
- Makes dependency updates visible and reviewable through Git history.
- Particularly useful for application projects where consistent installations matter.

**Q8. Does a lockfile guarantee identical environments across all platforms?**

- No.
- Some packages have platform-specific dependencies or compiled binaries.
- Different operating systems and architectures may require different distributions.
- A lockfile improves reproducibility but does not guarantee identical runtime behaviour.
- Testing on the target deployment environment is still necessary.

### 9. Interview Tips

- Explain declaration versus resolution versus installation.
- Understand the difference between direct and transitive dependencies.
- Explain why reproducible environments matter when multiple developers work on the same project.
- Don't describe `uv.lock` as simply a list of packages; it records the resolved dependency graph and associated resolution information.
- Distinguish dependency management from environment isolation.

### Practical Understanding — ResolveIQ Setup

**Status:** Understood

**Verified on:** 24 November 2026

- Initialised the Python project using `uv init --bare`.
- Configured `requires-python = ">=3.12"` in `pyproject.toml`.
- Ran `uv sync` successfully.
- Confirmed that uv selected Python 3.13.5.
- Verified creation of `.venv/` and `uv.lock`.
- Confirmed that `uv run python --version` executes successfully.
- Verified that `.venv/`, `decisions.md` and `interview_qa.md` are excluded from Git tracking.

**Key understanding demonstrated:**

- `pyproject.toml` declares project requirements.
- `uv.lock` records resolved dependency versions.
- `.venv` isolates installed project packages.
- `uv sync` recreates or synchronises the project environment using its configuration and lockfile.

**Implementation evidence:** Terminal output from the local ResolveIQ repository on 24 November 2026.
---

# 3. ResolveIQ Architecture Fundamentals

## 3.1 Retrieval-Augmented Generation (RAG)

**Status:** Planned for study and implementation

- RAG combines information retrieval with LLM generation.
- Relevant external information is retrieved and supplied as context to the LLM.
- Helps ground generated responses in a specified knowledge source.
- Retrieval quality directly affects answer quality.
- RAG does not automatically guarantee factual correctness.

**ResolveIQ application:**

- Retrieve relevant API documentation and changelogs.
- Supply retrieved evidence to the diagnosis model.
- Require citations to support the diagnosis.

**Interview questions:**

**Q1. What is RAG?**

- Retrieval-Augmented Generation.
- Combines an information retrieval system with an LLM.
- First retrieves relevant information from an external knowledge source.
- Supplies the retrieved information as context to the LLM.
- The LLM generates an answer using the supplied context and the user's query.
- Useful when answers need to rely on external or frequently changing information.

**Q2. Why use RAG instead of fine-tuning?**

- RAG is suitable when the model needs access to external or frequently updated knowledge.
- Documents can be updated in the retrieval system without retraining the model.
- Retrieved documents can be cited as evidence.
- Fine-tuning primarily changes model behaviour, style or task-specific capabilities through training.
- Fine-tuning is not generally the preferred method for continuously updating factual knowledge.
- RAG and fine-tuning solve different problems and can also be combined.

**Q3. What happens when retrieval returns irrelevant evidence?**

- The LLM receives context that does not properly address the query.
- It may generate an incorrect, incomplete or misleading response.
- Irrelevant context can distract the model from useful evidence.
- Retrieval quality should be evaluated independently.
- Improve query construction, chunking, metadata filtering and ranking.
- If sufficient relevant evidence is unavailable, the system should abstain or escalate.

**Q4. Does RAG eliminate hallucinations?**

- No.
- The LLM can still generate unsupported claims.
- Retrieved evidence may be irrelevant, incomplete, outdated or contradictory.
- The model may misinterpret the retrieved information.
- Citation validation, evidence checks, structured outputs and abstention can reduce risk.
- RAG improves access to relevant information but does not guarantee factual correctness.

---

## 3.2 Temporal Validity

**Status:** Planned for study and implementation

- Documents may have a period during which their contents are applicable.
- `valid_from` indicates when a document becomes valid.
- `valid_until` indicates when its validity ends.
- Historical retrieval must respect the incident date.
- Valid-time filtering prevents future or expired documentation from being treated as applicable evidence.

**Proposed ResolveIQ predicate:**

```sql
valid_from <= :incident_date
AND (
    valid_until IS NULL
    OR valid_until > :incident_date
)
```

**Important distinction:**

- Valid time represents when a fact is true in the real or documented domain.
- Transaction time represents when the system stored or knew that fact.
- Tracking both is the foundation of bitemporal modelling.
- Phase 1 implements valid-time filtering only.

**Interview questions:**

**Q1. What is valid time?**

- Valid time represents when a fact or piece of information is applicable in the real-world domain.
- For ResolveIQ, it represents the period during which a document or documented behaviour applies.
- `valid_from` indicates the beginning of validity.
- `valid_until` indicates the end of validity.
- It allows the system to retrieve evidence applicable to a historical incident date.

**Q2. What is transaction time?**

- Transaction time represents when a fact was recorded in the database.
- It tracks when the system stored or knew about a particular piece of information.
- It is different from when that information was actually valid.
- Example: Documentation may have been valid from January, but the system may only ingest it in March.
- Transaction time helps reconstruct what the system knew at a particular point in its history.

**Q3. What is bitemporal modelling?**

- A database modelling approach that tracks two time dimensions.
- Valid time: When the information applies in the domain.
- Transaction time: When the information was stored in the database.
- Allows queries based on both when something was true and when the system knew it.
- Useful for historical auditing, corrections and as-of queries.
- ResolveIQ Phase 1 uses valid-time filtering only; bitemporal modelling is planned for a later phase.

**Q4. Why is ordinary vector retrieval insufficient for historical incident diagnosis?**

- Vector similarity measures semantic relevance, not historical applicability.
- A document can be highly relevant to a query but may not have been valid on the incident date.
- Future documentation could incorrectly influence a historical diagnosis.
- Expired or superseded documentation could also be retrieved.
- ResolveIQ must combine semantic retrieval with deterministic temporal metadata filtering.
- This ensures retrieved evidence is both relevant and valid for the incident date.

---

## 3.3 Evidence-Grounded Diagnosis and Abstention

**Status:** Planned for study and implementation

- Diagnosis should be supported by retrieved evidence.
- Citations should point to actual stored source material.
- Insufficient evidence should not be converted into a confident answer.
- Contradictory evidence should trigger cautious handling or escalation.
- Deterministic validation should handle checks that do not require LLM reasoning.

**Interview questions:**

**Q1. What is abstention?**

- Abstention is when an AI system deliberately avoids giving a definitive answer.
- It happens when the available evidence is insufficient, unreliable or contradictory.
- Instead of guessing, the system communicates uncertainty or requests human review.
- In ResolveIQ, abstention prevents unsupported incident diagnoses.

**Q2. When should an AI system abstain?**

- When retrieval returns no sufficiently relevant evidence.
- When retrieved evidence does not support a diagnosis.
- When evidence is contradictory and the conflict cannot be resolved.
- When required incident details are missing.
- When the system cannot establish that the evidence was valid for the incident date or API version.
- When the confidence or evidence quality does not meet defined requirements.

**Q3. How can citation accuracy be validated?**

- Check that every cited source identifier exists in the database.
- Verify that the cited chunk actually belongs to the referenced document.
- Verify that the quoted or referenced content supports the associated claim.
- Check that the source was valid for the incident date and applicable API version.
- Ensure citations point to stored source material rather than fabricated identifiers.
- Use deterministic checks for identifiers, metadata and source existence.
- Semantic support may require additional evaluation; checking that a citation exists alone does not prove that it supports the claim.

**Q4. Why should evidence validation not rely entirely on an LLM?**

- LLMs can make mistakes when interpreting evidence.
- They may incorrectly approve unsupported claims or citations.
- Deterministic checks are more reliable for exact conditions such as source existence, identifier matching and date boundaries.
- Python validation logic is easier to test and reproduce.
- LLMs can assist with semantic interpretation, but deterministic rules should handle checks that can be expressed precisely.

---

# 4. Development Workflow and Engineering Practices

**Status:** Adopted as project working principles

- Use Git for version control.
- Keep commits meaningful and focused.
- Keep secrets outside version control.
- Use isolated Python environments.
- Declare project dependencies explicitly.
- Separate application responsibilities into appropriate modules.
- Use type hints and validation.
- Prefer structured logging over application-level `print()` debugging.
- Test important behaviour before claiming success.
- Verify actual command and test output.
- Avoid unnecessary abstractions and microservices.
- Distinguish planned, implemented and tested functionality in documentation.
- Prefer deterministic Python for retrieval filtering, citation validation and other rule-based checks.

---

# 5. ResolveIQ Interview Preparation — Project-Specific Topics

**Status:** Planned

The following areas will be expanded as implementation progresses:

- FastAPI request lifecycle and dependency injection.
- Pydantic request and response validation.
- HTTP methods, status codes and REST API design.
- PostgreSQL schema design and indexing.
- SQL joins, constraints and transactions.
- SQLAlchemy 2.0 ORM and session management.
- pgvector and similarity search.
- Embeddings and chunking strategies.
- Vector retrieval and metadata filtering.
- Temporal database modelling.
- LLM integration and structured outputs.
- Citation validation and abstention.
- Docker and deployment.
- Pytest fixtures and integration testing.
- Evaluation methodology and baseline comparison.
- Authentication, authorisation and API security.

## 5.1 HTTP Fundamentals

**Status:** Learned

### 1. What is HTTP?

- HTTP (Hypertext Transfer Protocol) is an application-layer protocol used for communication between clients and servers.
- A client sends an HTTP request, and the server processes it and returns an HTTP response.
- It is stateless: each request is independent by default. The server does not automatically remember previous requests.
- HTTPS is HTTP secured using TLS encryption, providing confidentiality, integrity and server authentication.

**Basic request-response cycle:**

1. Client sends an HTTP request.
2. Server receives and processes the request.
3. Server returns an HTTP response.
4. Client interprets the response.

### 2. Structure of an HTTP Request

An HTTP request generally contains:

- **Method:** Specifies the intended operation, such as GET or POST.
- **URL:** Identifies the target resource.
- **Headers:** Carry additional information about the request.
- **Body:** Contains data sent to the server, commonly with POST, PUT or PATCH.

Example:

```http
POST /api/tickets HTTP/1.1
Host: localhost:8000
Content-Type: application/json
Authorization: Bearer <token>

{
    "title": "API authentication failure",
    "api_version": "2025-06-30"
}
```

### 3. Structure of an HTTP Response

An HTTP response generally contains:

- **Status code:** Indicates the result of the request.
- **Headers:** Provide metadata about the response.
- **Body:** Contains the returned data, error information or other content.

Example:

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
    "id": 101,
    "status": "created"
}
```

### 4. Important HTTP Methods

| Method | Purpose | Typical use |
|---|---|---|
| GET | Retrieve a resource | Fetch a ticket |
| POST | Submit data or create a resource | Create a ticket |
| PUT | Replace a resource | Replace ticket details |
| PATCH | Partially update a resource | Update ticket status |
| DELETE | Delete a resource | Delete a ticket |

**Important distinctions:**

- GET should be safe: it should not cause an intended change to server state.
- PUT is generally used for complete replacement of a resource.
- PATCH is used for partial modification.
- POST is commonly used for resource creation or operations that don't fit other methods.
- GET requests should not rely on a request body for standard API design.
- PUT and DELETE are idempotent by HTTP semantics.
- GET is safe and therefore also idempotent.
- POST is not generally idempotent.
- PATCH is not guaranteed to be idempotent; it depends on the operation.

**Idempotency:** An operation is idempotent when performing it multiple times has the same intended effect on server state as performing it once.

### 5. Important HTTP Status Codes

| Code | Meaning | Example |
|---|---|---|
| 200 | OK | Successful GET request |
| 201 | Created | Resource successfully created |
| 202 | Accepted | Request accepted for asynchronous processing |
| 204 | No Content | Successful operation with no response body |
| 301 | Moved Permanently | Resource permanently redirected |
| 302 | Found | Temporary redirection |
| 400 | Bad Request | Invalid request |
| 401 | Unauthorized | Missing or invalid authentication |
| 403 | Forbidden | Authenticated user lacks permission |
| 404 | Not Found | Resource does not exist |
| 405 | Method Not Allowed | HTTP method unsupported by endpoint |
| 409 | Conflict | Request conflicts with current resource state |
| 422 | Unprocessable Content | Request content cannot be processed or validated |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Internal Server Error | Unexpected server-side failure |
| 502 | Bad Gateway | Invalid response from upstream server |
| 503 | Service Unavailable | Server temporarily unavailable |
| 504 | Gateway Timeout | Upstream server did not respond in time |

**Important distinctions:**

- 4xx generally indicates a client-side request problem.
- 5xx generally indicates a server-side or upstream failure.
- 401 means authentication is missing or invalid.
- 403 means the server understands the request but refuses to authorise it.
- 404 means the requested resource could not be found.
- 422 is commonly returned by FastAPI when request validation fails.

### 6. Important HTTP Headers

Headers carry metadata about requests and responses.

| Header | Purpose |
|---|---|
| Content-Type | Describes the format of the message body |
| Accept | Indicates which response formats the client accepts |
| Authorization | Carries authentication credentials |
| Host | Identifies the target host |
| User-Agent | Identifies the client software |
| Cache-Control | Controls caching behaviour |
| Content-Length | Indicates message body size in bytes |

**Important distinction:**

- `Content-Type: application/json` means the body is JSON.
- `Accept: application/json` means the client prefers a JSON response.

### 7. Interview Questions

**Q1. What is HTTP, and how does its request-response cycle work?**

- Application-layer communication protocol.
- Client sends a request containing method, URL, headers and optionally a body.
- Server processes the request.
- Server returns a response containing status code, headers and optionally a body.
- Communication is stateless by default.

**Q2. What is the difference between HTTP and HTTPS?**

- HTTP transfers data without TLS encryption.
- HTTPS uses HTTP over TLS.
- TLS provides encryption, integrity and server authentication.
- HTTPS protects sensitive information during transmission.

**Q3. What is the difference between PUT and PATCH?**

- PUT generally replaces the complete resource representation.
- PATCH applies partial modifications.
- PUT is idempotent by HTTP semantics.
- PATCH is not inherently idempotent.

**Q4. What is the difference between 401 and 403?**

- 401: Authentication is missing or invalid.
- 403: The server refuses access because the requester lacks permission.
- Authentication establishes identity; authorisation determines permitted actions.

**Q5. What does it mean for an HTTP method to be idempotent?**

- Repeating the same operation has the same intended effect on server state as performing it once.
- GET, PUT and DELETE are idempotent according to HTTP semantics.
- POST is not generally idempotent.
- Idempotency matters for retries and reliable API behaviour.

**Q6. What is the difference between Content-Type and Accept?**

- Content-Type describes the format of the request or response body.
- Accept specifies the response media types the client can accept.

**Interview tips:**

- Be able to explain the complete request-response cycle.
- Know the commonly used methods and status codes.
- Understand authentication versus authorisation.
- Explain idempotency with a practical example.
- Don't confuse HTTP status codes with application-specific error codes.

---

## 5.2 REST API Design

**Status:** Learned

### 1. What is REST?

- REST stands for Representational State Transfer.
- It is an architectural style for designing networked applications.
- REST APIs expose resources through identifiable URLs.
- Clients interact with resources using HTTP methods.
- JSON is commonly used for exchanging resource representations, although REST is not restricted to JSON.

### 2. Important REST Principles

**Client-server separation:**

- Client and server have separate responsibilities.
- The client handles the user-facing interaction.
- The server manages application logic and data.

**Statelessness:**

- Each request should contain the information needed to process it.
- The server should not depend on stored client session context to understand the request.
- Authentication credentials or tokens are commonly sent with requests.

**Cacheability:**

- Responses should indicate whether they can be cached.
- Caching can reduce repeated requests and improve performance.

**Uniform interface:**

- Resources are identified through URLs.
- Standard HTTP methods define interactions.
- Representations are exchanged between client and server.
- Consistent API conventions make systems easier to understand.

**Layered system:**

- A client does not need to know whether it is communicating directly with the application server or through intermediaries such as proxies and gateways.

**Code on demand:**

- An optional REST constraint where servers can provide executable code to clients.
- Not commonly used in typical backend JSON APIs.

### 3. Resources and Endpoints

- A resource is an entity exposed by an API.
- An endpoint is a URL through which a client accesses or operates on a resource.
- Resource names should generally be nouns rather than verbs.
- Use plural resource names consistently where appropriate.

**Example ResolveIQ endpoints:**

```text
POST   /api/v1/tickets
GET    /api/v1/tickets/{ticket_id}
GET    /api/v1/diagnoses/{diagnosis_id}
GET    /api/v1/health
```

**Good API design practices:**

- Use meaningful resource names.
- Use HTTP methods to communicate the intended operation.
- Keep URL structures predictable.
- Use query parameters for filtering, sorting and pagination.
- Use path parameters to identify specific resources.
- Return appropriate HTTP status codes.
- Maintain consistent error-response structures.
- Version APIs deliberately when backward-incompatible changes are introduced.

### 4. Path Parameters, Query Parameters and Request Bodies

**Path parameters:**

- Identify a specific resource or resource hierarchy.
- Example: `/tickets/101`
- The ticket ID identifies the resource.

**Query parameters:**

- Modify or filter the results of a request.
- Example: `/tickets?status=open&limit=20`
- Commonly used for filtering, sorting, pagination and optional search criteria.

**Request body:**

- Carries structured data submitted to the server.
- Commonly used with POST, PUT and PATCH.
- JSON is a common request-body format.

### 5. JSON

- JSON stands for JavaScript Object Notation.
- A lightweight text-based data-interchange format.
- Supports objects, arrays, strings, numbers, booleans and null.
- Commonly used in REST APIs because it is readable and widely supported.
- Python can convert JSON data into native objects using its `json` module.

Example:

```json
{
    "ticket_id": 101,
    "status": "open",
    "api_version": "2025-06-30",
    "resolved": false
}
```

### 6. Pagination

Pagination divides large result sets into smaller responses.

Common approaches:

- **Offset-based:** Uses `limit` and `offset`.
- **Cursor-based:** Uses a cursor representing a position in the result set.

Example:

```text
GET /api/v1/tickets?limit=20&offset=40
```

Why pagination matters:

- Avoids returning excessively large responses.
- Reduces memory and processing requirements.
- Improves API response times.
- Makes large datasets easier to consume.

### 7. API Versioning

API versioning allows an API to evolve while managing compatibility with existing clients.

Common approaches:

- URL versioning: `/api/v1/tickets`
- Header-based versioning.
- Query-parameter versioning.

For ResolveIQ, distinguish API versioning from document validity:

- API version identifies the version of the external API involved in an incident.
- Document validity dates determine when documentation applies.
- Both can influence evidence retrieval.

### 8. Interview Questions

**Q1. What is REST?**

- An architectural style for networked applications.
- Organises API interactions around resources.
- Uses standard HTTP methods.
- Emphasises stateless communication, a uniform interface and other architectural constraints.

**Q2. What is the difference between a resource and an endpoint?**

- A resource is an entity exposed by the API.
- An endpoint is a URL through which the client interacts with that resource.
- Example: A ticket is a resource; `/api/v1/tickets/101` is an endpoint.

**Q3. What is the difference between path and query parameters?**

- Path parameters identify a specific resource.
- Query parameters filter or modify the result of a request.
- Example: `/tickets/101` identifies a ticket; `/tickets?status=open` filters tickets.

**Q4. Why are REST APIs stateless?**

- Each request contains the information needed to process it.
- The server does not rely on previous client requests to understand the current request.
- Simplifies horizontal scaling and reduces session-state dependencies.
- Statelessness does not mean the server cannot store application data.

**Q5. Why is JSON commonly used in REST APIs?**

- Human-readable format.
- Lightweight compared with many alternative formats.
- Supported by most programming languages.
- Naturally represents structured data through objects and arrays.

**Q6. What is API versioning, and why is it needed?**

- Allows an API to evolve while managing compatibility.
- Helps existing clients continue using supported API contracts.
- Allows breaking changes to be introduced in a controlled manner.
- Commonly implemented through URL, header or query-parameter versioning.

**Q7. What is pagination, and why is it important?**

- Divides a large result set into smaller responses.
- Reduces response size and resource consumption.
- Improves performance and client usability.
- Common approaches include offset-based and cursor-based pagination.

**Interview tips:**

- Be able to design a small CRUD API and justify its endpoints.
- Know when to use path parameters, query parameters and request bodies.
- Explain statelessness without incorrectly claiming that the server stores no data.
- Understand that REST is an architectural style, not simply an API that returns JSON.

---

## 5.3 FastAPI Fundamentals

**Status:** Learned

### 1. What is FastAPI?

- A modern Python web framework for building APIs.
- Built around Python type hints.
- Uses Starlette for its underlying web framework capabilities.
- Uses Pydantic for data parsing and validation.
- Supports asynchronous request handling.
- Automatically generates OpenAPI specifications and interactive API documentation.

### 2. Application Instance

A FastAPI application begins by creating an application instance.

```python
from fastapi import FastAPI

app = FastAPI()
```

- `FastAPI()` creates the application object.
- The object is used to register endpoints and configure the application.
- The ASGI server runs the application.

### 3. Path Operations

A path operation connects an HTTP method and URL path to a Python function.

Example:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "healthy"}
```

Important concepts:

- `@app.get()` registers a GET endpoint.
- `/health` is the endpoint path.
- `health_check()` is the path operation function.
- Returning a Python dictionary produces a JSON response by default.

Common decorators:

- `@app.get()`
- `@app.post()`
- `@app.put()`
- `@app.patch()`
- `@app.delete()`

### 4. Path Parameters and Query Parameters

FastAPI identifies parameters from their position and type annotations.

Example:

```python
@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: int):
    return {"ticket_id": ticket_id}
```

- `ticket_id` is a path parameter because it appears in the route.
- FastAPI validates and converts it to an integer.

Query parameter example:

```python
@app.get("/tickets")
def list_tickets(limit: int = 10):
    return {"limit": limit}
```

- `limit` is a query parameter.
- Its default value is 10.
- Example request: `/tickets?limit=20`

### 5. Request Bodies and Pydantic Models

FastAPI uses Pydantic models to define and validate structured request data.

Example:

```python
from pydantic import BaseModel

class TicketCreate(BaseModel):
    title: str
    api_version: str

@app.post("/tickets")
def create_ticket(ticket: TicketCreate):
    return ticket
```

- `TicketCreate` defines the expected request structure.
- FastAPI parses the incoming JSON.
- Pydantic validates the data.
- Invalid input produces a validation error response.
- The function receives a validated model instance.

### 6. Response Models

The `response_model` parameter defines the expected response structure.

Example:

```python
from pydantic import BaseModel
from fastapi import FastAPI

app = FastAPI()

class TicketResponse(BaseModel):
    id: int
    title: str

@app.get("/tickets/{ticket_id}", response_model=TicketResponse)
def get_ticket(ticket_id: int):
    return {
        "id": ticket_id,
        "title": "Authentication failure"
    }
```

Why response models matter:

- Validate returned response data.
- Define the public response schema.
- Filter out fields not included in the response model.
- Improve generated API documentation.
- Separate internal database models from public API contracts.

### 7. Automatic API Documentation

FastAPI generates documentation using OpenAPI.

Default documentation endpoints:

- `/docs`: Interactive Swagger UI.
- `/redoc`: ReDoc documentation.
- `/openapi.json`: Generated OpenAPI schema.

Benefits:

- Makes endpoints discoverable.
- Displays request and response schemas.
- Allows developers to test endpoints interactively.
- Helps frontend and backend developers coordinate API contracts.

### 8. HTTPException and Error Handling

FastAPI provides `HTTPException` for returning HTTP errors.

Example:

```python
from fastapi import HTTPException

@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: int):
    if ticket_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Invalid ticket ID"
        )

    return {"ticket_id": ticket_id}
```

Important distinction:

- `return` sends a successful response.
- `raise HTTPException` interrupts normal execution and produces an HTTP error response.
- Avoid exposing internal exception details or secrets to API clients.

### 9. Dependency Injection

FastAPI provides dependency injection through `Depends`.

- A dependency is a reusable component required by a path operation.
- FastAPI resolves the dependency and supplies its result to the endpoint.
- Useful for database sessions, authentication, shared validation and common services.
- Helps separate endpoint logic from supporting responsibilities.

Example:

```python
from fastapi import Depends, FastAPI

app = FastAPI()

def get_current_user():
    return {"username": "developer"}

@app.get("/profile")
def get_profile(user: dict = Depends(get_current_user)):
    return user
```

This is a simplified example. A real authentication dependency must validate credentials rather than return a hardcoded user.

### 10. Synchronous vs Asynchronous Endpoints

FastAPI supports both `def` and `async def` path operation functions.

**Synchronous (`def`):**

- Suitable for ordinary blocking functions.
- FastAPI runs synchronous path operations in a thread pool.
- Useful when working with blocking libraries.

**Asynchronous (`async def`):**

- Uses Python's asynchronous programming model.
- Can await non-blocking I/O operations.
- Useful for concurrent network or database operations when the libraries support async.

Important distinctions:

- `async def` does not automatically make code faster.
- Calling blocking code directly inside an async endpoint can block the event loop.
- Use async-compatible libraries when you need non-blocking I/O.
- Do not use `async` merely for appearance.

### 11. ASGI and Uvicorn

- ASGI stands for Asynchronous Server Gateway Interface.
- It is a standard interface between asynchronous Python web servers and applications.
- FastAPI is an ASGI application.
- Uvicorn is an ASGI server commonly used to run FastAPI applications.
- Uvicorn receives HTTP requests and communicates with the application through ASGI.

Example development command:

```bash
uv run uvicorn app.main:app --reload
```

- `app.main`: Python module path.
- `app`: FastAPI application instance.
- `--reload`: Restarts the development server when code changes.
- Reload mode is intended for development, not production.

### 12. Interview Questions

**Q1. What is FastAPI?**

- Python framework for building APIs.
- Uses type hints for validation and documentation.
- Uses Pydantic for data validation.
- Built on Starlette.
- Supports asynchronous endpoints.
- Generates OpenAPI documentation automatically.

**Q2. What is a path operation in FastAPI?**

- A function associated with an HTTP method and URL path.
- Registered using decorators such as `@app.get()` and `@app.post()`.
- FastAPI invokes the function when a matching request arrives.

**Q3. How does FastAPI validate request data?**

- Uses type annotations and Pydantic models.
- Parses incoming request data.
- Validates it against the declared types and constraints.
- Returns a validation error response when the data is invalid.

**Q4. What is dependency injection in FastAPI?**

- A mechanism for supplying reusable components to endpoints.
- Implemented using `Depends`.
- Useful for database sessions, authentication and shared services.
- Reduces duplication and improves separation of responsibilities.

**Q5. What is the difference between `def` and `async def` endpoints?**

- `def` is synchronous and blocking operations run in a thread pool when used as a path operation.
- `async def` supports non-blocking asynchronous operations.
- Async endpoints should use awaitable, async-compatible operations.
- Blocking operations inside async endpoints can block the event loop.

**Q6. What is the purpose of `response_model`?**

- Defines the expected response structure.
- Validates and serialises response data.
- Filters fields not included in the response model.
- Improves generated API documentation.

**Q7. What are `/docs` and `/redoc`?**

- Interactive API documentation interfaces generated by FastAPI.
- Both are based on the application's OpenAPI schema.
- `/docs` uses Swagger UI.
- `/redoc` uses ReDoc.

**Q8. What is ASGI, and why does FastAPI use it?**

- ASGI is the Asynchronous Server Gateway Interface.
- Defines communication between an ASGI server and an application.
- Supports asynchronous request handling.
- FastAPI is an ASGI application and can be served by Uvicorn.

**Interview tips:**

- Be able to write a small GET and POST endpoint without assistance.
- Explain how FastAPI uses Pydantic and type hints.
- Understand dependency injection rather than memorising only `Depends`.
- Know the difference between synchronous and asynchronous execution.
- Understand the roles of FastAPI, Starlette, ASGI and Uvicorn.

---

## 5.4 Pydantic v2 and Data Validation

**Status:** Learned

### 1. What is Pydantic?

- A Python library for data validation and serialisation.
- Uses Python type annotations to define expected data structures.
- Validates incoming data and produces structured Python objects.
- Commonly used by FastAPI for request and response validation.
- Pydantic v2 uses a high-performance validation core called `pydantic-core`.

### 2. BaseModel

`BaseModel` is the foundation for defining Pydantic data models.

Example:

```python
from pydantic import BaseModel

class TicketCreate(BaseModel):
    title: str
    api_version: str
    priority: int
```

- Each class attribute defines a field.
- Type annotations define the expected field types.
- Pydantic validates data when a model is created.
- Invalid data produces a `ValidationError`.

### 3. Required and Optional Fields

Example:

```python
from pydantic import BaseModel

class TicketCreate(BaseModel):
    title: str
    description: str | None = None
    priority: int = 1
```

- `title` is required.
- `description` can be a string or `None` and has a default of `None`.
- `priority` is optional during model creation because it has a default value.

Important distinction:

- `str | None` means the value can be a string or `None`.
- It does not by itself mean the field can be omitted.
- A field without a default is required, even if its type allows `None`.

### 4. Field Validation and Constraints

Pydantic supports constraints using `Field`.

Example:

```python
from pydantic import BaseModel, Field

class TicketCreate(BaseModel):
    title: str = Field(min_length=5, max_length=200)
    priority: int = Field(ge=1, le=5)
```

Common constraints:

- `min_length`: Minimum string length.
- `max_length`: Maximum string length.
- `ge`: Greater than or equal to.
- `gt`: Greater than.
- `le`: Less than or equal to.
- `lt`: Less than.
- `pattern`: Regular expression constraint for strings.

### 5. Model Validation and Serialisation

- Validation checks incoming data against the model definition.
- A valid model instance contains structured Python data.
- Serialisation converts the model into a representation suitable for output or storage.

Important methods in Pydantic v2:

| Method | Purpose |
|---|---|
| `model_validate()` | Validates data and creates a model instance |
| `model_dump()` | Converts a model into a Python dictionary |
| `model_dump_json()` | Serialises a model into a JSON string |
| `model_validate_json()` | Validates JSON data and creates a model instance |

Example:

```python
ticket = TicketCreate(
    title="Authentication failure",
    api_version="2025-06-30",
    priority=2
)

data = ticket.model_dump()
```

### 6. Custom Validators

Pydantic supports custom validation logic.

Common validator decorators:

- `@field_validator`: Validates an individual field.
- `@model_validator`: Validates the model as a whole, potentially using multiple fields.

Example:

```python
from pydantic import BaseModel, field_validator

class TicketCreate(BaseModel):
    title: str

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Title cannot be empty")
        return value
```

- Custom validators are useful when standard field constraints are insufficient.
- In Pydantic v2, use the current validator decorators rather than the deprecated v1 `@validator` pattern.

### 7. Request Models vs Response Models

- Request models define the data accepted from clients.
- Response models define the data exposed to clients.
- They may contain different fields because internal application data should not automatically be exposed.

Example:

```python
class TicketCreate(BaseModel):
    title: str
    description: str

class TicketResponse(BaseModel):
    id: int
    title: str
    status: str
```

This separation allows the server to maintain internal fields without exposing them in public responses.

### 8. Important Pydantic Configuration

Pydantic supports model configuration through `model_config` and `ConfigDict`.

Example:

```python
from pydantic import BaseModel, ConfigDict

class TicketCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str
    api_version: str
```

- `extra="forbid"` rejects unexpected fields.
- Other behaviours can be configured through model settings.
- Configuration should be chosen deliberately based on the API contract.

### 9. Pydantic v1 vs v2

Important differences:

| Pydantic v1 | Pydantic v2 |
|---|---|
| `dict()` | `model_dump()` |
| `json()` | `model_dump_json()` |
| `parse_obj()` | `model_validate()` |
| `parse_raw()` | `model_validate_json()` for JSON input |
| `@validator` | `@field_validator` |
| `@root_validator` | `@model_validator` |
| Inner `Config` class | `model_config` with `ConfigDict` |

- Pydantic v2 introduced a redesigned validation engine.
- New APIs should generally use v2 conventions.
- Avoid mixing old v1 examples with v2 code.

### 10. Interview Questions

**Q1. What is Pydantic?**

- Python library for data validation and serialisation.
- Uses type annotations to define expected data.
- Produces structured Python model instances.
- Commonly used by FastAPI for request and response validation.

**Q2. What is BaseModel?**

- Base class used to define Pydantic models.
- Fields are declared using class attributes and type annotations.
- Pydantic validates data against those field definitions.
- Invalid data produces a validation error.

**Q3. What is the difference between required and optional fields?**

- Required fields must be supplied when creating the model.
- Fields with defaults can be omitted.
- `str | None` allows a field to contain `None`, but does not automatically make it optional to omit.
- `description: str | None = None` is both nullable and omittable.

**Q4. What is the difference between validation and serialisation?**

- Validation checks whether input data satisfies the declared model structure and rules.
- Serialisation converts a validated model into a representation such as a dictionary or JSON string.
- Both are important when handling API requests and responses.

**Q5. What is the difference between `field_validator` and `model_validator`?**

- `field_validator` validates an individual field.
- `model_validator` validates the model as a whole.
- Model-level validation is useful when a rule depends on multiple fields.

**Q6. Why should request and response models be separate?**

- The data accepted from clients may differ from the data returned to them.
- Prevents exposing internal fields unintentionally.
- Allows independent validation and API contract design.
- Improves maintainability and security.

**Q7. What happens when invalid request data reaches a FastAPI endpoint?**

- FastAPI uses Pydantic to validate the incoming data.
- If validation fails, the endpoint function is not normally executed.
- FastAPI returns a structured validation error response, commonly with HTTP 422.
- The response identifies the validation issue.

**Interview tips:**

- Be able to define a Pydantic model and explain each field.
- Understand required fields, defaults, nullable fields and constraints.
- Know the difference between validation and serialisation.
- Use Pydantic v2 methods and decorators.
- Understand why request and response models should not automatically be the same.

---

## 5.5 Python Type Hints and Their Role in FastAPI

**Status:** Learned

### 1. What Are Type Hints?

- Type hints specify the expected types of variables, function parameters and return values.
- They improve code readability and make interfaces easier to understand.
- They help IDEs and static type checkers detect potential mistakes.
- Python does not generally enforce type hints at runtime by itself.
- Frameworks such as FastAPI and libraries such as Pydantic use type annotations for additional runtime behaviour.

Example:

```python
def calculate_total(price: float, quantity: int) -> float:
    return price * quantity
```

- `price: float` indicates the expected input type.
- `quantity: int` indicates the expected input type.
- `-> float` indicates the expected return type.

### 2. Common Type Hints

| Type hint | Meaning |
|---|---|
| `str` | String |
| `int` | Integer |
| `float` | Floating-point number |
| `bool` | Boolean |
| `list[str]` | List of strings |
| `dict[str, int]` | Dictionary with string keys and integer values |
| `str \| None` | String or None |
| `tuple[int, str]` | Tuple containing an integer and a string |

Python 3.10+ supports union syntax using `|`.

### 3. Optional and Union Types

Example:

```python
def get_ticket(ticket_id: int | None = None):
    ...
```

- `int | None` means the value can be an integer or `None`.
- A default value of `None` allows the caller to omit the argument.
- Type unions can represent multiple acceptable types.

### 4. Type Hints in FastAPI

FastAPI uses type annotations to understand endpoint parameters.

Example:

```python
@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: int):
    return {"ticket_id": ticket_id}
```

FastAPI uses the annotation to:

- Determine the expected parameter type.
- Parse and validate incoming values.
- Return a validation error for invalid values.
- Generate the correct parameter schema in OpenAPI documentation.

Type hints are therefore not just documentation in FastAPI; they help drive runtime request processing.

### 5. Type Hints and Pydantic Models

Example:

```python
from pydantic import BaseModel

class TicketCreate(BaseModel):
    title: str
    priority: int
```

- The type hints define the expected structure.
- Pydantic validates incoming data against the model.
- FastAPI integrates this validation into request processing.

### 6. Static Type Checking vs Runtime Validation

**Static type checking:**

- Analyses code without executing the application.
- Tools such as mypy and Pyright can detect type inconsistencies.
- Helps catch mistakes during development.

**Runtime validation:**

- Checks actual data while the application executes.
- Pydantic validates model data at runtime.
- FastAPI uses annotations and Pydantic integration to validate request data.

**Important distinction:**

Python type hints alone do not guarantee that runtime values match the declared types. Runtime validation requires an appropriate validation mechanism.

### 7. Interview Questions

**Q1. What are type hints in Python?**

- Annotations specifying expected types for variables, parameters and return values.
- Improve readability and maintainability.
- Help IDEs and static type checkers.
- Can also be used by frameworks for runtime processing.

**Q2. Does Python enforce type hints at runtime?**

- No, not by default.
- Python generally does not reject values simply because they violate annotations.
- Static type checkers can identify inconsistencies before execution.
- Pydantic and other runtime validation libraries can enforce data constraints.

**Q3. How does FastAPI use type hints?**

- Identifies parameter types.
- Parses and validates incoming request values.
- Determines whether parameters are path, query or body parameters based on their declaration and context.
- Generates OpenAPI schemas and interactive documentation.

**Q4. What is the difference between static type checking and runtime validation?**

- Static type checking analyses code without running the application.
- Runtime validation checks actual data during execution.
- mypy and Pyright are examples of static type checkers.
- Pydantic provides runtime data validation.

**Q5. Why are type hints important in backend development?**

- Make function contracts clearer.
- Improve code completion and editor support.
- Help detect type-related mistakes.
- Improve maintainability in larger codebases.
- Support frameworks such as FastAPI and validation libraries such as Pydantic.

**Interview tips:**

- Be comfortable reading and writing type annotations.
- Understand that type hints are not automatically runtime validation.
- Explain how FastAPI uses annotations to process requests and generate documentation.
- Distinguish static analysis from runtime validation.

---

## Practical Knowledge Checklist

Before beginning FastAPI implementation in ResolveIQ, I should be able to:

- [ ] Explain the HTTP request-response cycle.
- [ ] Distinguish GET, POST, PUT, PATCH and DELETE.
- [ ] Explain commonly used HTTP status codes.
- [ ] Explain authentication versus authorisation.
- [ ] Explain idempotency and why it matters.
- [ ] Design basic REST endpoints for CRUD operations.
- [ ] Distinguish path parameters, query parameters and request bodies.
- [ ] Explain statelessness and API versioning.
- [ ] Create a FastAPI application instance.
- [ ] Write basic GET and POST endpoints.
- [ ] Explain request and response models.
- [ ] Use Pydantic `BaseModel` and field constraints.
- [ ] Explain dependency injection using `Depends`.
- [ ] Distinguish synchronous and asynchronous endpoints.
- [ ] Explain FastAPI, Starlette, ASGI and Uvicorn.
- [ ] Explain Pydantic validation and serialisation.
- [ ] Use Python type hints and understand their limitations.
- [ ] Explain static type checking versus runtime validation.

**Knowledge status:** Learned — these topics have been studied previously. Upgrade to Understood only after demonstrating the concepts through the implementation review.

## 5.6 FastAPI Application Structure and Backend Foundations

**Status:** Planned for implementation

### 1. Application Entry Point

- The application entry point is the module that exposes the FastAPI application instance.
- It provides a clear starting point for the ASGI server.
- A common convention is `app/main.py`.
- Uvicorn imports the application using the module path and application variable.

Example:

```bash
uv run uvicorn app.main:app --reload
```

- `app.main`: Python module containing the application.
- `app`: FastAPI instance inside that module.
- `--reload`: Automatically restarts the development server when code changes.

### 2. Separation of Responsibilities

- A backend application should separate HTTP handling, business logic, data access and configuration.
- Route handlers should coordinate requests rather than contain all application logic.
- Business logic should be kept separate from HTTP-specific details.
- Database operations should be separated from request and response handling.
- This makes code easier to test, maintain and extend.

**ResolveIQ application structure (initial proposal):**

```text
app/
    __init__.py
    main.py
    api/
        __init__.py
        routes/
            __init__.py
    core/
        __init__.py
```

- `main.py`: Creates the FastAPI application and registers routers.
- `api/routes/`: Contains HTTP endpoint definitions.
- `core/`: Contains shared application configuration and core infrastructure.

This structure will grow only when the application needs additional responsibilities.

### 3. APIRouter

- `APIRouter` groups related endpoints into reusable route collections.
- Helps avoid defining every endpoint directly in `main.py`.
- Routers can be registered with the main FastAPI application using `include_router()`.
- Supports prefixes, tags and shared dependencies.

Example:

```python
from fastapi import APIRouter

router = APIRouter(prefix="/health", tags=["Health"])

@router.get("")
def health_check():
    return {"status": "healthy"}
```

Registering the router:

```python
app.include_router(router)
```

### 4. Health Check Endpoint

- A health endpoint provides a simple way to check whether the application responds.
- Commonly exposed as `/health` or `/healthz`.
- A basic liveness check confirms that the application process is running and responding.
- A readiness check indicates whether the application is ready to receive traffic.
- Database and external dependency checks may be added when required.
- A successful basic health response does not prove that every dependency is functioning.

**Important distinction:**

- Liveness: Is the application process alive?
- Readiness: Is the application ready to handle requests?
- Dependency health: Are required external systems, such as PostgreSQL, available?

### 5. HTTPException and Error Responses

- `HTTPException` is used to return an HTTP error response from a FastAPI endpoint.
- It accepts a status code and detail message.
- Raising it stops normal execution of the endpoint.
- Expected application errors should be handled deliberately.
- Unexpected internal exceptions should be logged without exposing sensitive implementation details to clients.

Example:

```python
from fastapi import HTTPException

raise HTTPException(
    status_code=404,
    detail="Ticket not found"
)
```

### 6. Configuration and Environment Separation

- Application configuration should be kept separate from business logic.
- Environment variables allow the same codebase to run in development, testing and production.
- Secrets should not be hardcoded or committed to Git.
- Configuration should be validated when the application starts.
- Environment-specific behaviour should be explicit rather than scattered throughout the code.

### 7. ASGI Server and Application Lifecycle

- FastAPI is an ASGI application.
- Uvicorn is commonly used to serve FastAPI applications.
- The ASGI server receives HTTP requests and communicates with the application.
- FastAPI supports application lifecycle management through lifespan handlers.
- Lifespan logic can initialise and release shared resources such as database connection pools.
- Resources should be cleaned up when the application shuts down.

**Important distinction:**

- Creating the FastAPI application does not itself start a network server.
- Uvicorn runs the application and listens for incoming requests.
- Application startup and shutdown are separate from individual request handling.

### 8. Interview Questions

**Q1. Why should we not put every endpoint in `main.py`?**

- It makes the entry-point module difficult to maintain as the application grows.
- Separating routers groups related endpoints.
- Business logic and database access can be organised independently.
- Improves readability, testing and maintainability.

**Q2. What is APIRouter?**

- A FastAPI component for grouping related endpoints.
- Allows routes to be organised into separate modules.
- Registered with the application using `include_router()`.
- Supports prefixes, tags and shared dependencies.

**Q3. What is the difference between liveness and readiness checks?**

- Liveness checks whether the application process is alive.
- Readiness checks whether the application can handle incoming traffic.
- An application can be alive but not ready if a required dependency is unavailable.

**Q4. What is the role of Uvicorn?**

- Uvicorn is an ASGI server.
- Runs the FastAPI application.
- Listens for incoming HTTP requests.
- Communicates with the application through the ASGI interface.

**Q5. What is the purpose of application lifespan management?**

- Handles application startup and shutdown operations.
- Initialises shared resources when the application starts.
- Releases resources when the application shuts down.
- Useful for database connection pools and other long-lived resources.

**Interview tips:**

- Be able to explain the application entry point and module path used by Uvicorn.
- Understand why routers are separated from the main application.
- Distinguish liveness, readiness and dependency health.
- Explain the difference between the FastAPI application and the ASGI server.
- Avoid creating unnecessary layers or folders before the application requires them.

### Practical Understanding — First FastAPI Application

**Status:** Implemented

**Date:** 24 November 2026

**Implementation completed:**

- Created the FastAPI application instance using `FastAPI()`.
- Implemented a GET endpoint at `/health`.
- Returned a Python dictionary as the endpoint response.
- Started the application using Uvicorn.
- Verified the `/health` endpoint returned the expected JSON response.
- Verified that FastAPI's interactive Swagger UI loaded at `/docs`.

**Code implemented:**

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "healthy"}
```

**Conceptual understanding demonstrated:**

- `FastAPI()` creates the application instance.
- Uvicorn imports and serves the application instance.
- `@app.get()` registers a function as a GET path operation.
- FastAPI invokes the registered function when a matching request arrives.
- FastAPI serialises the returned dictionary into a JSON HTTP response.
- Swagger UI exposes the generated API documentation.

**Verification evidence:** User confirmed the expected `/health` response and successful access to `/docs`.

### 9. Organising FastAPI Routes with APIRouter

**Status:** Planned for implementation

#### 9.1 Why Separate API Routes?

- In a small application, defining endpoints directly in `main.py` is manageable.
- As an application grows, keeping every endpoint in one file makes it difficult to maintain.
- Separating routes groups related endpoints into individual modules.
- Improves readability, maintainability and testability.
- Allows different parts of the application to evolve independently.

**ResolveIQ example:**

- Health routes: Application health checks.
- Ticket routes: Ticket submission and retrieval.
- Diagnosis routes: Diagnosis results.
- Document routes: Document management and ingestion.

Each group can have its own route module.

#### 9.2 What is APIRouter?

- `APIRouter` is a FastAPI class used to group related path operations.
- It allows endpoints to be defined outside the main application module.
- A router can contain multiple HTTP methods and endpoints.
- Routers can define shared prefixes, tags and dependencies.
- A router is not a separate FastAPI application; it is a collection of routes that can be registered with an application.

Example:

```python
from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
def health_check():
    return {"status": "healthy"}
```

Here:
- `APIRouter()` creates a router instance.
- `@router.get()` registers a GET endpoint with that router.
- The endpoint is not yet part of the main application until the router is included.

#### 9.3 What is include_router()?

- `include_router()` registers an APIRouter with a FastAPI application or another router.
- It makes the router's endpoints available through the application.
- The main application can register multiple routers.
- This keeps application setup separate from individual endpoint definitions.

Example:

```python
from fastapi import FastAPI
from app.api.routes.health import router as health_router

app = FastAPI()

app.include_router(health_router)
```

The health endpoint is now accessible through the main FastAPI application.

#### 9.4 Router Prefixes

- A prefix is a common URL path segment applied to every endpoint in a router.
- Helps organise endpoints under a consistent URL structure.
- Avoids repeating the same path segment in every route declaration.

Example:

```python
router = APIRouter(prefix="/tickets")

@router.get("/")
def list_tickets():
    return {"tickets": []}

@router.get("/{ticket_id}")
def get_ticket(ticket_id: int):
    return {"ticket_id": ticket_id}
```

Resulting endpoints:

```text
GET /tickets/
GET /tickets/{ticket_id}
```

A router prefix is combined with the individual endpoint path.

#### 9.5 Router Tags

- Tags group related endpoints in automatically generated API documentation.
- They improve organisation in Swagger UI and ReDoc.
- Tags affect documentation organisation, not the actual URL.

Example:

```python
router = APIRouter(
    prefix="/tickets",
    tags=["Tickets"]
)
```

All endpoints registered through this router appear under the Tickets group in the generated API documentation.

#### 9.6 How the Components Work Together

1. Create an APIRouter in a separate route module.
2. Define related endpoints using decorators such as `@router.get()` and `@router.post()`.
3. Optionally configure a common prefix and tags.
4. Import the router into the main application module.
5. Register it using `app.include_router()`.
6. FastAPI exposes the registered endpoints through the application.

**ResolveIQ request flow:**

```text
Client
  |
  v
Uvicorn
  |
  v
FastAPI application (main.py)
  |
  v
Registered APIRouter
  |
  v
Matching path operation
  |
  v
HTTP response
```

#### 9.7 Python Imports and Module Paths

- Python imports allow code defined in one module to be reused in another.
- A module is identified through its import path.
- Python uses its module search path to locate imported modules.
- When running the application from the project root, the project package can generally be imported using its package path.
- Absolute imports make dependencies between application modules easier to understand.

Example:

```python
from app.api.routes.health import router
```

This imports `router` from the `health.py` module inside the `app.api.routes` package.

**Important practices:**

- Run the application from the project root.
- Use consistent import conventions.
- Avoid circular imports, where two modules depend on each other through imports.
- Keep the direction of dependencies clear.
- Avoid importing the main application instance into route modules. Route modules should define routers independently.

#### 9.8 Responsibilities of main.py

- Creates the FastAPI application instance.
- Registers application-level configuration and middleware when required.
- Includes API routers.
- Configures application-level lifecycle behaviour when needed.
- Should not contain all endpoint implementations or business logic.

As the project grows, `main.py` should remain a relatively small application entry point.

#### 9.9 Common Mistakes

- Defining every endpoint in `main.py` as the application grows.
- Creating routers but forgetting to register them with `include_router()`.
- Importing modules using incorrect package paths.
- Accidentally repeating URL prefixes.
- Using tags as though they change endpoint URLs.
- Creating circular imports between route modules and the main application.
- Adding too many layers and files before they are actually needed.

#### 9.10 Interview Questions

**Q1. Why should we separate API routes into different modules?**

- Keeps related endpoints organised.
- Improves readability and maintainability.
- Reduces the size and complexity of `main.py`.
- Makes testing and extending individual API areas easier.
- Supports separation of responsibilities.

**Q2. What is APIRouter in FastAPI?**

- A class used to group related path operations.
- Allows endpoints to be defined in separate modules.
- Supports prefixes, tags and dependencies.
- Its routes become part of the application when registered using `include_router()`.

**Q3. What is the purpose of include_router()?**

- Registers an APIRouter with a FastAPI application or another router.
- Makes the router's endpoints available through the application.
- Allows the application to combine multiple route groups.

**Q4. What is the difference between a router prefix and a tag?**

- Prefix changes the URL path of every endpoint in the router.
- Tag groups endpoints in the generated API documentation.
- Prefix affects routing; tags affect documentation organisation.

**Q5. Is APIRouter a separate FastAPI application?**

- No.
- It is a collection of path operations.
- It does not independently act as the main ASGI application.
- Its routes are incorporated into an application using `include_router()`.

**Q6. Why should route modules avoid importing the main application instance?**

- Creates unnecessary coupling between route definitions and application setup.
- Can introduce circular imports.
- Makes modules harder to reuse and test independently.
- Route modules should define routers; the application entry point should register them.

**Q7. What happens when a request reaches an endpoint registered through APIRouter?**

- Uvicorn receives the HTTP request and passes it to the FastAPI application.
- FastAPI matches the HTTP method and URL against its registered routes.
- The matching path operation function is invoked.
- FastAPI processes the returned value and constructs the HTTP response.

**Interview tips:**

- Be able to explain why `main.py` should remain small.
- Understand the relationship between `APIRouter()` and `include_router()`.
- Know how prefixes and tags differ.
- Be comfortable tracing an import path.
- Explain how circular imports can occur and how to avoid them.

### Practical Understanding — Organising Routes with APIRouter

**Status: Implemented**  
**Conceptual status: Understood**  
**Date: 24 November 2026**

#### Implementation

Created a separate health-check router in `app/api/routes/health.py`.

```python
from fastapi import APIRouter

router = APIRouter()

@router.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy"}
```

Registered the router in `app/main.py`.

```python
from fastapi import FastAPI
from app.api.routes.health import router as health_router

app = FastAPI()

app.include_router(health_router)
```

#### Verified behaviour

- `/health` returned `{"status": "healthy"}`.
- `/docs` loaded and displayed the Health tag.
- `/unhealth` returned `404 Not Found` after the unrelated endpoint was removed.
- The application successfully served the endpoint through the registered router.

#### Concepts demonstrated

- `APIRouter()` creates a router object for grouping related endpoints.
- Route decorators register endpoint functions on that router.
- `app.include_router()` registers the router's routes with the main FastAPI application.
- Router prefixes modify URL paths.
- Router tags organise endpoints in Swagger UI without changing their URLs.
- `main.py` acts as the application entry point and router registration point rather than containing every endpoint implementation.

#### Important distinction

Registering a router does not execute its endpoint functions. Endpoint functions execute when incoming HTTP requests match their registered routes.

#### Interview takeaway

Separating endpoints into routers improves modularity and maintainability. The main FastAPI application composes these routers into one application, keeping route implementation separate from application setup.

## 5.7 Pydantic Request Models and FastAPI Request Validation

**Status: Learning**
**Purpose:** Understand how ResolveIQ receives, validates and structures incoming incident tickets.

### 1. What is Pydantic?

Pydantic is a Python library used for data validation, parsing and serialization.

It allows developers to define the expected structure of data using Python classes and type annotations.

For example:

```python
from pydantic import BaseModel

class Ticket(BaseModel):
    title: str
    description: str
    api_version: str
```

This class describes the expected structure of a ticket.

When data is passed to Pydantic, it checks whether the supplied values satisfy the model's declared types and constraints.

#### Why do we need Pydantic?

Consider a client sending this JSON:

```json
{
    "title": "Authentication failure",
    "description": "API returns HTTP 401",
    "api_version": "2025-06-30"
}
```

Without structured validation, our application would need to manually inspect every field and handle missing or incorrectly formatted values.

Pydantic provides a consistent validation mechanism.

In ResolveIQ, this matters because an incident diagnosis depends on reliable input. Missing incident dates or API versions could cause the system to retrieve incorrect documentation.

### 2. BaseModel

`BaseModel` is the primary class used to define Pydantic models.

Our models inherit from it:

```python
from pydantic import BaseModel

class Ticket(BaseModel):
    title: str
    description: str
```

Here:

- `Ticket` is our own model.
- `BaseModel` provides Pydantic's validation and serialization functionality.
- `title` and `description` are model fields.
- Their type annotations specify the expected data types.

When an instance is created, Pydantic validates the supplied data.

```python
ticket = Ticket(
    title="Authentication failure",
    description="API returns HTTP 401"
)
```

If required data is missing or invalid, Pydantic raises a validation error.

### 3. Pydantic Fields and Field Constraints

Pydantic provides `Field()` to define additional constraints and metadata for model fields.

Example:

```python
from pydantic import BaseModel, Field

class Ticket(BaseModel):
    title: str = Field(min_length=5, max_length=150)
    description: str = Field(min_length=10)
```

Here:

- `min_length` defines the minimum permitted string length.
- `max_length` defines the maximum permitted string length.

Other useful constraints include:

| Constraint   | Purpose                             |
| ------------ | ----------------------------------- |
| `min_length` | Minimum string or collection length |
| `max_length` | Maximum string or collection length |
| `ge`         | Greater than or equal to            |
| `gt`         | Greater than                        |
| `le`         | Less than or equal to               |
| `lt`         | Less than                           |

Example:

```python
priority: int = Field(ge=1, le=5)
```

This restricts priority to integers between 1 and 5.

Constraints help reject invalid input before it reaches application logic.

### 4. Required Fields, Optional Fields and None

This distinction is important in Pydantic v2.

Consider:

```python
class Ticket(BaseModel):
    title: str
    description: str
    environment: str | None
    customer_reference: str | None = None
```

The fields behave differently:

| Field                | Required? | Can be None? |
| -------------------- | --------- | ------------ |
| `title`              | Yes       | No           |
| `description`        | Yes       | No           |
| `environment`        | Yes       | Yes          |
| `customer_reference` | No        | Yes          |

Important distinction:

- `str | None` means the field accepts either a string or `None`. It is still required if no default is provided.
- `str | None = None` means the field can be omitted and defaults to `None`.

In older Pydantic versions, optional-field behaviour differed. Do not rely on older tutorials when implementing Pydantic v2 models.

### 5. Type Validation and Parsing

Pydantic validates data against declared types.

For example:

```python
class Ticket(BaseModel):
    priority: int
```

A value such as `3` is valid.

By default, Pydantic may also convert certain compatible input values into the declared type. This is called parsing or coercion.

For example, the string `"3"` may be converted to the integer `3`.

This behaviour is useful for accepting compatible input, but it should not be assumed that every incorrect value can be converted.

#### Strict validation

Pydantic also supports strict validation, which reduces or prevents type coercion.

Strictness is useful when silently converting a value could create incorrect behaviour.

Trade-off:

- Normal validation is more flexible.
- Strict validation gives tighter control over input types.

Choose strictness deliberately based on the API contract.

### 6. How FastAPI Uses Pydantic Models

FastAPI integrates Pydantic directly into its request-handling process.

Example:

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Ticket(BaseModel):
    title: str
    description: str

@app.post("/tickets")
def create_ticket(ticket: Ticket):
    return {"received": ticket.title}
```

When a client sends a POST request containing a JSON body:

1. FastAPI receives the HTTP request.
2. It identifies that the endpoint expects a `Ticket` model.
3. It reads the JSON request body.
4. Pydantic validates the data against the `Ticket` model.
5. If validation succeeds, FastAPI passes a validated `Ticket` instance to the endpoint function.
6. The endpoint executes.

The endpoint does not need to manually parse the JSON body.

#### Why use a model instead of accepting a dictionary?

A dictionary does not inherently enforce a defined schema.

A Pydantic model provides:

- Defined fields.
- Type validation.
- Required and optional field rules.
- Field constraints.
- Consistent data structure.
- Automatic API schema generation.

### 7. HTTP 422 — Unprocessable Content

FastAPI normally returns HTTP `422 Unprocessable Entity` when request data fails validation.

For example, suppose the endpoint expects:

```json
{
    "title": "Authentication failure",
    "description": "API returns HTTP 401"
}
```

But the client sends:

```json
{
    "title": "Error"
}
```

The request is syntactically valid JSON, but it does not satisfy the expected model:

- `title` is too short if a minimum length is configured.
- `description` is missing.

FastAPI returns a validation error response instead of executing the endpoint function.

This is useful because invalid input is rejected at the API boundary.

#### Important distinction

- `400 Bad Request` is a general client-error status.
- `422` is commonly used by FastAPI for request validation failures.
- `500 Internal Server Error` indicates an unexpected server-side failure.

Do not confuse a client sending invalid data with an internal server error.

### 8. Extra Fields and API Contracts

Consider a client sending:

```json
{
    "title": "Authentication failure",
    "description": "API returns HTTP 401",
    "random_field": "unexpected"
}
```

What should happen to `random_field`?

Pydantic's default extra-field behaviour is to ignore extra fields.

However, we can configure a model to forbid them:

```python
from pydantic import BaseModel, ConfigDict

class Ticket(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str
    description: str
```

Now an unexpected field causes validation to fail.

Possible policies:

| Policy   | Behaviour           |
| -------- | ------------------- |
| `ignore` | Ignore extra fields |
| `forbid` | Reject extra fields |
| `allow`  | Retain extra fields |

An API should choose a policy deliberately.

For ResolveIQ, rejecting unexpected fields may help maintain a clear and predictable ticket contract. This is a proposed design choice, not yet an implemented decision.

### 9. Request Models vs Response Models

Request models define the data accepted by an API.

Response models define the structure of data returned by an API.

Example:

```python
from pydantic import BaseModel

class TicketRequest(BaseModel):
    title: str
    description: str

class TicketResponse(BaseModel):
    ticket_id: str
    status: str
```

FastAPI supports response models:

```python
@app.post("/tickets", response_model=TicketResponse)
def create_ticket(ticket: TicketRequest):
    return {
        "ticket_id": "TICKET-001",
        "status": "received"
    }
```

The `response_model` declaration tells FastAPI what structure the response should follow.

It also provides response validation, serialization and API documentation.

#### Why separate request and response models?

The data accepted from a client does not necessarily match the data returned by the server.

For example:

- A client submits a ticket title and description.
- The server may generate a ticket ID.
- The server may return a processing status.
- Internal database fields should not automatically become part of the public API response.

Separate models make the API contract explicit and reduce accidental exposure of internal data.

### 10. Pydantic Serialization

Pydantic models are Python objects, not ordinary dictionaries or JSON strings.

Example:

```python
ticket = TicketRequest(
    title="Authentication failure",
    description="API returns HTTP 401"
)
```

To convert a model into a Python dictionary:

```python
ticket.model_dump()
```

To convert a model into a JSON string:

```python
ticket.model_dump_json()
```

Important distinction:

- `model_dump()` returns a Python dictionary.
- `model_dump_json()` returns a JSON-formatted string.

FastAPI handles response serialization in its normal response-processing pipeline. We generally do not need to manually call `model_dump_json()` when returning ordinary data from an endpoint.

### 11. Validation vs Business Logic

Pydantic validation and business logic solve different problems.

#### Validation

Checks whether the supplied data follows the expected structure and constraints.

Examples:

- Is `title` a string?
- Is `description` present?
- Is `incident_date` in a valid datetime format?
- Is the string within the permitted length?

#### Business logic

Checks whether the supplied information makes sense for the application's purpose.

Examples:

- Does the requested API version exist in the supported corpus?
- Is the incident date compatible with the requested version?
- Is sufficient information available to diagnose the incident?

A request can pass Pydantic validation and still fail a business rule.

For ResolveIQ, keep these responsibilities separate. Do not put document retrieval, temporal filtering or diagnosis logic inside Pydantic models.

### 12. How This Fits ResolveIQ

Our first public API input will represent an incident ticket.

The request contract will eventually need to capture information such as:

- Incident title or summary.
- Detailed incident description.
- API version involved.
- Incident date or timestamp.
- Potentially the affected endpoint, HTTP status code and environment.

These are candidate fields, not a final schema.

We need to decide which fields are mandatory, which can be optional and which require constraints.

Why this matters:

ResolveIQ's retrieval process depends on the API version and incident date. If these values are missing or ambiguous, the system may not be able to select historically valid documentation.

Pydantic will validate the structure and basic correctness of the incoming ticket. Later application logic will determine whether the ticket contains enough information to perform a reliable diagnosis.

### 13. Interview Questions

**Q1. What is Pydantic?**

Pydantic is a Python library used for data validation, parsing and serialization. It uses type annotations and model definitions to validate structured data.

**Q2. What is BaseModel?**

`BaseModel` is the main Pydantic class that provides validation and serialization functionality to models that inherit from it.

**Q3. How does FastAPI use Pydantic?**

FastAPI uses Pydantic models to validate incoming request data, create structured Python objects, validate responses and generate API schemas.

**Q4. What happens when a request body fails Pydantic validation?**

FastAPI normally returns a 422 validation response, and the endpoint function is not executed.

**Q5. What is the difference between `str | None`** and **`str | None = None` in Pydantic v2?**

The first field is required but accepts `None`. The second field can be omitted and defaults to `None`.

**Q6. What is the difference between `model_dump()`** and **`model_dump_json()`?**

`model_dump()` returns a Python dictionary. `model_dump_json()` returns a JSON string.

**Q7. What is the difference between a request model and a response model?**

A request model defines the structure of incoming data. A response model defines and validates the structure of outgoing data.

**Q8. What is the difference between validation and business logic?**

Validation checks whether data satisfies structural and field-level constraints. Business logic checks whether the data makes sense according to application rules.

**Q9. What is `Field()` used for?**

`Field()` defines additional constraints and metadata for Pydantic model fields, such as minimum length, maximum length and numeric boundaries.

**Q10. What does `extra="forbid"` do?**

It rejects input containing fields that are not declared in the Pydantic model.

**Q11. Why should we avoid putting business logic inside Pydantic models?**

It separates responsibilities. Models validate data, while application services and business logic handle operations such as retrieval, temporal filtering and diagnosis.

### Practical Knowledge Checklist

Before implementing the ResolveIQ ticket request model, make sure you can:

- Explain what Pydantic and `BaseModel` do.
- Define fields using Python type annotations.
- Distinguish required fields from nullable and optional fields.
- Apply constraints using `Field()`.
- Explain how FastAPI validates a request body.
- Explain why invalid request bodies normally produce HTTP 422.
- Distinguish request models from response models.
- Explain `model_dump()` and `model_dump_json()`.
- Distinguish structural validation from business logic.
- Explain how invalid or missing API-version and incident-date information could affect ResolveIQ retrieval.


## 5.8 Pytest Fundamentals

**Status: Learning**  
**Purpose:** Understand automated testing and learn how to test ResolveIQ's Python backend.

### 1. What is Software Testing?

Software testing is the process of checking whether an application behaves as expected.

Consider a simple function:

```python
def add(a: int, b: int) -> int:
    return a + b
```

We expect:

```python
add(2, 3) == 5
```

A test verifies this expected behaviour.

Testing helps identify bugs, prevent regressions and verify that changes do not break existing functionality.

In ResolveIQ, tests will eventually verify:

- Valid incident tickets are accepted.
- Invalid tickets are rejected.
- Temporal filtering excludes documents outside their validity period.
- Retrieval returns relevant evidence.
- Unsupported diagnoses trigger abstention.

### 2. What is pytest?

Pytest is a Python testing framework used to discover, execute and report automated tests.

It provides a simple syntax for writing tests and supports features such as fixtures, parameterization and exception testing.

Install it as a development dependency:

```bash
uv add --dev pytest
```

#### Why a development dependency?

- FastAPI is required to run the application.
- Pytest is required during development and testing.
- The testing framework generally does not need to be installed in the production runtime environment.

`uv add --dev pytest` records pytest as a development dependency in the project configuration and updates the lockfile.

### 3. How Does Pytest Discover Tests?

By default, pytest discovers:

- Files named `test_*.py` or `*_test.py`.
- Functions whose names begin with `test_`.

Example:

```python
def test_addition():
    assert 2 + 3 == 5
```

Here:

- `test_addition()` is a test function.
- `assert` checks whether the expression is true.
- If true, the test passes.
- If false, the test fails.

Run tests using:

```bash
uv run pytest
```

The `-v` option enables verbose output:

```bash
uv run pytest -v
```

### 4. Understanding Assertions

`assert` is a Python statement used to check whether a condition is true.

Example:

```python
def test_ticket_title():
    title = "Authentication failure"

    assert len(title) > 5
```

If the condition is true, the test passes.

If false, Python raises an `AssertionError`, and pytest reports the test as failed.

Other examples:

```python
assert 2 + 3 == 5
assert "hello".upper() == "HELLO"
assert None is None
```

For ResolveIQ:

```python
assert ticket.title == "Authentication failure"
```

This verifies that the ticket model contains the expected title.

### 5. Positive and Negative Testing

Testing is not limited to checking whether valid input works.

#### Positive testing

Checks whether valid input is accepted and produces the expected behaviour.

Example:

- A ticket with all required fields is accepted.
- A valid HTTP status code is accepted.

#### Negative testing

Checks whether invalid input is rejected correctly.

Example:

- A title shorter than the permitted minimum is rejected.
- A naive datetime is rejected.
- An unexpected field is rejected.

Both types are necessary. An API that accepts valid input but also accepts invalid input may still contain serious bugs.

### 6. Understanding Exceptions in Tests

Python raises exceptions when an operation encounters an error.

Pydantic raises `ValidationError` when input does not satisfy a model's validation rules.

For example:

```python
from pydantic import ValidationError

TicketRequest(
    title="Bug",
    description="API returns HTTP 401",
    api_version="2025-06-30",
    incident_at="2026-11-20T10:30:00Z"
)
```

If the title violates the model's minimum length, Pydantic raises a `ValidationError`.

We need a way to test that this exception is raised.

### 7. pytest.raises()

`pytest.raises()` verifies that a particular exception occurs.

Example:

```python
import pytest
from pydantic import ValidationError

def test_invalid_title():
    with pytest.raises(ValidationError):
        TicketRequest(
            title="Bug",
            description="API returns HTTP 401",
            api_version="2025-06-30",
            incident_at="2026-11-20T10:30:00Z"
        )
```

Explanation:

- `pytest.raises(ValidationError)` declares the expected exception.
- The `with` statement creates a context in which pytest checks for that exception.
- If the expected exception is raised, the test passes.
- If no exception is raised, the test fails.
- If a different exception is raised, the test also fails.

This is useful for testing Pydantic validation rules.

### 8. Reusable Test Data

Repeating the same valid input in multiple tests creates unnecessary duplication.

Instead, define reusable test data:

```python
VALID_TICKET = {
    "title": "Authentication failure",
    "description": "API returns HTTP 401",
    "api_version": "2025-06-30",
    "incident_at": "2026-11-20T10:30:00Z"
}
```

Create a model using:

```python
ticket = TicketRequest(**VALID_TICKET)
```

The `**` operator unpacks a dictionary into keyword arguments.

This is equivalent to:

```python
ticket = TicketRequest(
    title="Authentication failure",
    description="API returns HTTP 401",
    api_version="2025-06-30",
    incident_at="2026-11-20T10:30:00Z"
)
```

We can create modified test data without changing the original dictionary:

```python
invalid_ticket = {
    **VALID_TICKET,
    "title": "Bug"
}
```

This copies the original fields and overrides the title.

#### What are pytest fixtures?

Fixtures are reusable functions that provide test data, setup or resources to test functions.

They are useful when multiple tests need the same setup.

We will introduce fixtures when the test suite becomes more complex. They are not necessary for the first ticket-schema tests.

### 9. Understanding Pytest Output

Example:

```text
============================= test session starts =============================
collected 3 items

tests/test_example.py::test_addition PASSED
tests/test_example.py::test_subtraction PASSED
tests/test_example.py::test_invalid_value FAILED

=========================== 1 failed, 2 passed ================================
```

Interpretation:

- `collected 3 items`: pytest discovered three tests.
- `PASSED`: the test behaved as expected.
- `FAILED`: the test did not behave as expected.

A failed test does not automatically mean the application is broken. The test expectation itself might be incorrect.

Investigate the failure and determine whether the problem is in the application or the test.

### 10. How Testing Fits ResolveIQ

Testing will protect the behaviour of our backend as the project grows.

Examples:

| Component | What we will test |
|---|---|
| Pydantic schemas | Valid and invalid ticket inputs |
| API endpoints | HTTP status codes and response structure |
| Database layer | Database operations and constraints |
| Temporal retrieval | Only historically valid documents are retrieved |
| Diagnosis | Output follows the expected structure |
| Citation validation | Citations refer to retrieved evidence |
| Abstention | Insufficient evidence does not produce an unsupported diagnosis |

We should write tests for deterministic application logic rather than relying exclusively on manually checking API responses.

### 11. Interview Questions

**Q1. What is pytest?**

Pytest is a Python testing framework used to discover, execute and report automated tests.

**Q2. What is an assertion?**

An assertion checks whether a condition is true. If false, it raises an `AssertionError`.

**Q3. What is the difference between positive and negative testing?**

Positive testing verifies that valid input behaves correctly. Negative testing verifies that invalid input is rejected correctly.

**Q4. What does `pytest.raises()` do?**

It verifies that a particular exception is raised by a block of code.

**Q5. Why use reusable test data?**

It reduces duplication and makes tests easier to maintain.

**Q6. What is a pytest fixture?**

A fixture is a reusable function that provides test data, setup or resources to test functions.

**Q7. What does `uv add --dev pytest` do?**

It adds pytest as a development dependency rather than a normal runtime dependency.

**Q8. Does a failed test always mean the application code is incorrect?**

No. The test itself may contain an incorrect expectation. The failure must be investigated to identify the actual cause.

### Practical Knowledge Checklist

Before writing the ResolveIQ ticket-schema tests, make sure you can:

- Explain what automated testing is.
- Explain what pytest does.
- Understand pytest test-file and function naming conventions.
- Write basic assertions.
- Distinguish positive and negative tests.
- Use `pytest.raises()` to test expected exceptions.
- Reuse test data with dictionaries and the `**` operator.
- Read basic pytest output.
- Explain why tests are important for preventing regressions.

### Practical Learning — First Pytest Tests

**Status:** Practised and verified  
**Date:** 25 November 2026

- Created and executed tests using pytest.
- Learned pytest test discovery conventions: test files and functions should follow the `test_` naming pattern.
- Used `assert` to verify expected results.
- Used `pytest.raises(ValidationError)` to verify that Pydantic rejects invalid input.
- Understood the distinction between positive tests (valid input is accepted) and negative tests (invalid input is rejected).
- Used dictionary unpacking (`**valid_response`) to reuse test data and override individual fields.

**Verification:** Ran `uv run python -m pytest -v`. All 3 tests passed: one basic arithmetic test, one valid ticket-schema test and one invalid ticket-schema test.

**Key understanding:** Valid input should create a Pydantic model successfully; invalid input should raise `ValidationError`. `pytest.raises()` must contain the operation expected to raise that exception.

### Practical Understanding — Ticket Request Schema and Validation

**Status:** Implemented and tested  
**Date:** 25 November 2026

Implemented `TicketRequest` using Pydantic v2 with the following validation rules:

- Required fields: `title`, `description`, `api_version`, and `incident_at`.
- Optional fields: `affected_endpoint`, `http_status_code`, `environment`, and `additional_context`.
- Enforced field-length constraints and HTTP status-code range (100–599).
- Used `AwareDatetime` to require timezone-aware incident timestamps.
- Configured `extra="forbid"` to reject unexpected request fields.
- Limited `additional_context` to 500 characters.

**Testing:** Created pytest tests covering valid input, invalid input, missing optional fields, invalid HTTP status codes, naive timestamps, unexpected fields, and excessive additional-context length.

**Verification:** Ran `uv run python -m pytest -v`. All 9 tests passed, including the basic arithmetic test.

**Key understanding:**
- Pydantic validates incoming data against the request contract.
- FastAPI normally returns HTTP 422 when request-body validation fails.
- `extra="forbid"` keeps the request structure predictable but is not a complete prompt-injection defence.
- Timezone-aware timestamps represent unambiguous moments and are necessary for reliable temporal comparisons.
- `AwareDatetime` does not automatically convert timestamps to UTC.

## 5.9 Building POST Endpoints and Response Models in FastAPI

### 1. Understanding HTTP POST

HTTP defines methods that describe the intended action on a resource.

Common methods:

| Method | Typical purpose                      |
| ------ | ------------------------------------ |
| GET    | Retrieve a resource                  |
| POST   | Submit data or initiate an operation |
| PUT    | Replace a resource                   |
| PATCH  | Partially update a resource          |
| DELETE | Delete a resource                    |

**POST** is commonly used when a client submits data to a server for processing or resource creation.

Example:

- A client submits an incident ticket.
- The server validates the ticket.
- The server acknowledges receipt or creates a ticket resource.

POST is not inherently idempotent. Repeating the same POST request can create multiple resources or trigger an operation more than once.

Idempotency becomes important when clients retry requests after network failures. We may address it in a later ResolveIQ phase.

### 2. Understanding the HTTP Request Body

An HTTP request can contain:

- A method, such as POST.
- A URL or endpoint path.
- Headers, such as `Content-Type`.
- A request body containing data.

For JSON requests, the client normally sends:

`Content-Type: application/json`

Example request body:

```json
{
  "title": "Authentication failures after API upgrade",
  "description": "Requests started returning HTTP 401 after upgrading the API version.",
  "api_version": "2025-06-30",
  "incident_at": "2026-11-25T21:00:00+05:30",
  "http_status_code": 401
}
```

The JSON body carries the ticket data. FastAPI will parse it and validate it against our `TicketRequest` model.

### 3. How FastAPI Processes a Request Body

When an endpoint declares a Pydantic model as a parameter, FastAPI treats it as request-body data.

Example:

```python
@app.post("/tickets")
def submit_ticket(ticket: TicketRequest):
    return {"message": "Ticket received"}
```

The process is:

1. The client sends an HTTP POST request with JSON.
2. FastAPI reads the request body.
3. FastAPI parses the JSON.
4. Pydantic validates the parsed data against `TicketRequest`.
5. If validation succeeds, FastAPI passes the validated model instance to the endpoint.
6. The endpoint executes.
7. FastAPI serializes the returned data into an HTTP response.

If validation fails, FastAPI returns a validation error response, normally HTTP 422. The endpoint function does not execute.

This is why request validation should be handled by the schema rather than manually repeated inside every endpoint.

### 4. What Is a Response Model?

A request model defines what the API accepts.

A response model defines what the API returns.

These are separate contracts.

For example:

- `TicketRequest`: contains the incident information submitted by the client.
- `TicketSubmissionResponse`: describes the acknowledgement returned by the API.

FastAPI supports response models through the `response_model` parameter:

```python
@app.post("/tickets", response_model=TicketSubmissionResponse)
def submit_ticket(ticket: TicketRequest):
    ...
```

The response model provides several benefits:

- Documents the expected response structure.
- Validates returned data.
- Serializes the response into the declared format.
- Filters out fields that are not part of the response schema.
- Adds response information to the generated OpenAPI documentation.

**Important:** A response model is not a substitute for authorization or security checks. It controls the response structure, but access to sensitive data must be enforced separately.

### 5. Why Keep Request and Response Schemas Separate?

Consider a ticket submission.

The client sends:

- Title
- Description
- API version
- Incident timestamp
- Optional incident details

The server may eventually maintain:

- Ticket ID
- Processing status
- Diagnosis
- Citations
- Creation timestamp

These are not necessarily the same fields.

If one model is used for both input and output, it becomes harder to control which fields clients can submit and which fields the server owns.

Separate schemas provide a clear boundary between client input and server output.

In ResolveIQ, the request and response models will therefore be separate.

### 6. Choosing the Correct HTTP Status Code

Common success status codes:

| Code         | Meaning                               | Typical use                                        |
| ------------ | ------------------------------------- | -------------------------------------------------- |
| 200 OK       | Request succeeded                     | Successful operation or acknowledgement            |
| 201 Created  | A resource was created                | Successfully creating and returning a new resource |
| 202 Accepted | Request accepted for later processing | Asynchronous or queued work                        |

Which one should ResolveIQ use?

At this milestone, the endpoint will validate a ticket and return an acknowledgement. It will not yet persist the ticket in a database or queue it for background processing.

Therefore, **200 OK** is appropriate for this initial implementation.

Later:

- If the endpoint persists a new ticket resource, 201 Created may be appropriate.
- If the endpoint queues a ticket for asynchronous diagnosis, 202 Accepted may be appropriate.

Choose status codes based on what the server actually does, not what we intend to build later.

### 7. How `response_model` and Return Values Work Together

Example:

```python
from pydantic import BaseModel
from typing import Literal

class TicketSubmissionResponse(BaseModel):
    status: Literal["received"]
    message: str
```

The endpoint can return an instance of this model:

```python
return TicketSubmissionResponse(
    status="received",
    message="Ticket received successfully"
)
```

FastAPI serializes the model into JSON.

The client receives:

```json
{
  "status": "received",
  "message": "Ticket received successfully"
}
```

`Literal["received"]` restricts the status field to the exact value `"received"`.

This is useful when an API has a small, predefined set of possible states.

### 8. The Difference Between Validation and Business Logic

Validation answers:

- Is the title long enough?
- Is the timestamp timezone-aware?
- Is the HTTP status code within the allowed range?
- Are unexpected fields present?

Business logic answers:

- Does this ticket contain enough information to diagnose?
- Which documents should be retrieved?
- Which API version and incident date should be used?
- Is the available evidence sufficient to produce a diagnosis?

Pydantic handles data validation. The application handles business logic.

As ResolveIQ grows, we should avoid putting retrieval, database queries and LLM calls directly inside route functions. Those responsibilities will belong in separate application/service components.

For this milestone, the endpoint only validates and acknowledges receipt.

### 9. The Request Lifecycle in ResolveIQ

The current implementation will follow this simplified flow:

```text
Client
  |
  | POST /tickets (JSON)
  v
FastAPI
  |
  | Parse and validate request
  v
TicketRequest (Pydantic model)
  |
  | Valid request
  v
Endpoint function
  |
  | Return acknowledgement
  v
TicketSubmissionResponse
  |
  v
HTTP JSON response
```

Later milestones will extend the flow with database persistence, retrieval and diagnosis.

### 10. OpenAPI and Swagger Documentation

FastAPI generates OpenAPI documentation from:

- Registered routes
- HTTP methods
- Request models
- Response models
- Type annotations and other metadata

The Swagger UI at `/docs` provides an interactive way to inspect and call the API.

After implementing `POST /tickets`, the documentation should show:

- The POST method and `/tickets` path.
- The expected request-body schema.
- Required and optional fields.
- The response schema.
- The documented success status code.

This documentation is generated from the application definitions; we do not need to manually write a separate API specification for this milestone.

### 11. Error Handling at This Stage

FastAPI already handles request-model validation errors.

For example:

- Missing required fields.
- Invalid timestamp.
- HTTP status code outside the permitted range.
- Unexpected request fields.

These should produce validation errors before the endpoint runs.

Do not add broad `try/except Exception` blocks merely to catch every possible error. That can hide the actual cause of failures.

We will introduce deliberate application-level error handling when the endpoint begins interacting with external systems and the database.

### 12. ResolveIQ Implementation Scope

At the end of this milestone:

**Implemented**

- `POST /tickets` endpoint.
- Request validation using the existing `TicketRequest` schema.
- Separate response schema.
- Structured JSON acknowledgement.
- Correct HTTP success status code.
- Route registration in the main FastAPI application.

**Not implemented yet**

- Database persistence.
- Ticket ID generation.
- Background processing.
- Document retrieval.
- LLM-based diagnosis.
- Diagnosis citations or abstention.

The endpoint is a working API boundary, not yet the complete ticket-processing pipeline.

### 13. Interview Questions

**Q1. What is the difference between GET and POST?**

GET is generally used to retrieve resources. POST submits data or initiates an operation. POST requests commonly carry data in the request body.

**Q2. Is POST idempotent?**

Not inherently. Repeating a POST request may create duplicate resources or trigger an operation multiple times.

**Q3. How does FastAPI validate a POST request body?**

FastAPI parses the request body and passes the data to Pydantic for validation against the declared model. The endpoint executes only if validation succeeds.

**Q4. What is the difference between a request model and a response model?**

A request model defines accepted client input. A response model defines the structure of data returned by the server.

**Q5. Why should request and response models be separate?**

The client and server have different responsibilities. The server may generate fields that clients must not control, and the response may expose only a subset of the internal data.

**Q6. What does `response_model` do in FastAPI?**

It validates, serializes and filters endpoint response data according to the declared Pydantic model, and contributes to OpenAPI documentation.

**Q7. What is the difference between HTTP 200, 201 and 202?**

200 means the request succeeded. 201 means a resource was created. 202 means the request was accepted for later processing.

**Q8. Why are we using 200 for the current ResolveIQ endpoint?**

The current endpoint only validates and acknowledges the submitted ticket. It does not yet persist a resource or queue asynchronous work.

**Q9. Why should retrieval and LLM calls not be placed directly inside the route function?**

Route functions should handle HTTP concerns. Retrieval and diagnosis are application responsibilities. Separating them improves testability, maintainability and reuse.

**Q10. What is OpenAPI, and how does FastAPI use it?**

OpenAPI is a specification for describing HTTP APIs. FastAPI generates an OpenAPI schema from routes, type annotations and Pydantic models, which powers the interactive documentation.

### 14. Practical Knowledge Checklist

Before implementation, make sure you can explain:

- [x] What POST is used for.
- [x] What a JSON request body is.
- [x] How FastAPI passes a Pydantic model to an endpoint.
- [x] What a response model does.
- [x] Why request and response schemas should be separate.
- [x] The difference between HTTP 200, 201 and 202.
- [x] How FastAPI generates Swagger documentation.
- [x] Why business logic should not accumulate inside route functions.

### Practical Implementation — POST /tickets Endpoint

**Status:** Implemented and manually tested  
**Date:** 26 November 2026

#### 1. Files Created or Modified

| File | Responsibility |
|---|---|
| `app/schemas/response.py` | Defines the ticket submission response model |
| `app/api/routes/tickets.py` | Defines the POST `/tickets` endpoint |
| `app/main.py` | Registers the tickets router with the main FastAPI application |

#### 2. Implementation Details

**Response schema**

Created `TicketSubmissionResponse` using Pydantic.

Fields:
- `status`: restricted to the literal value `"received"`.
- `message`: string containing the acknowledgement.

**Tickets router**

Created an `APIRouter` instance and registered the `POST /tickets` endpoint.

The endpoint:
- Accepts a `TicketRequest` model.
- Uses Pydantic validation through FastAPI.
- Declares `TicketSubmissionResponse` as its response model.
- Returns a structured acknowledgement.
- Uses HTTP 200 for successful submission.

**Application registration**

Imported the tickets router into `app/main.py` and registered it using `app.include_router()`.

The existing health router was preserved.

#### 3. Manual Verification Results

Verified through FastAPI Swagger UI at `/docs`.

| Test case | Actual result |
|---|---|
| Valid ticket submission | HTTP 200 |
| Missing required `title` | HTTP 422 |
| `http_status_code = 99` | HTTP 422 |
| Existing `GET /health` endpoint | `{"status": "healthy"}` |

All four checks passed based on manual testing.

These were manual API checks, not automated endpoint tests using pytest.

#### 4. Key Understanding

- `APIRouter()` creates a collection of related API routes.
- `app.include_router()` registers those routes with the main FastAPI application.
- FastAPI parses incoming JSON and validates it against the declared Pydantic request model.
- The endpoint receives a validated Pydantic model instance rather than an unvalidated JSON dictionary.
- A response model defines and enforces the API response structure.
- FastAPI can infer a response model from a valid return type annotation if `response_model` is not explicitly provided.
- Route functions should remain focused on HTTP concerns. Database operations and diagnosis logic should be separated into application/service components.

#### 5. Current Limitations

The endpoint currently acknowledges receipt only.

It does not:
- Persist tickets in a database.
- Generate ticket IDs.
- Queue background processing.
- Retrieve documentation.
- Generate diagnoses.
- Return citations or abstentions.

These capabilities belong to subsequent milestones.

## 5.10 Database Fundamentals, PostgreSQL and SQLAlchemy 2.0

### 1. What Is a Database?

A database is an organised system for storing, managing and retrieving data.

Applications need persistent storage because data held only in Python variables disappears when the application process stops.

For ResolveIQ, we need to persist:

API documentation and changelogs.

Document metadata, including API version and validity dates.

Document chunks.

Embeddings associated with chunks.

Submitted incident tickets.

Eventually, diagnosis results and citations.

A database gives us a reliable place to store and query this information.

### 2. What Is a Relational Database?

A relational database stores data in tables consisting of rows and columns.

For example, consider a simplified tickets table:

id

title

api_version

http_status_code

1

Authentication failure

2025-06-30

401

2

Payment timeout

2025-09-01

504

A table represents a type of entity, such as tickets.

A row represents one record.

A column represents an attribute of that record.

A schema defines the structure of database objects, including tables, columns and constraints.

Relational databases are useful when data has a defined structure and relationships between entities.

### 3. What Is SQL?

SQL stands for Structured Query Language. It is used to interact with relational databases.

Common SQL operations:

Operation

Purpose

SELECT

Retrieve records

INSERT

Add records

UPDATE

Modify records

DELETE

Remove records

CREATE

Create database objects

ALTER

Modify database objects

DROP

Remove database objects

Example:

SELECT title, api_version
FROM tickets
WHERE http_status_code = 401;

This retrieves the title and API version of tickets with HTTP status code 401.

SQL is declarative: we specify what data we want, while the database engine determines how to retrieve it.

### 4. Primary Keys

A primary key uniquely identifies each row in a table.

Example:

CREATE TABLE tickets (
    id BIGINT PRIMARY KEY,
    title VARCHAR(150) NOT NULL
);

Here, id is the primary key.

Properties:

Must be unique.

Cannot contain NULL.

Each table can have only one primary key constraint, although that key may consist of multiple columns.

In application databases, primary keys are commonly generated automatically.

Possible choices include:

Integer or big integer identifiers.

UUID identifiers.

A UUID is a 128-bit identifier designed to provide a very large space of unique values. It can be useful when identifiers need to be generated across different systems without coordinating a central sequence.

We will choose an identifier strategy when designing the actual schema.

### 5. Foreign Keys and Relationships

A foreign key connects records across tables.

Suppose ResolveIQ has two tables:

documents

id

title

1

Authentication guide

2

Payment guide

chunks

id

document_id

content

101

1

Authentication requirements...

102

1

Token expiry behaviour...

103

2

Payment request requirements...

The document_id column in chunks references the id column in documents.

Example:

FOREIGN KEY (document_id) REFERENCES documents(id)

This establishes referential integrity: a chunk cannot reference a document that does not exist, unless the database constraint is deliberately configured otherwise.

A document can have many chunks. This is a one-to-many relationship.

Common relationship types:

One-to-one: one record relates to one record.

One-to-many: one record relates to multiple records.

Many-to-many: multiple records on either side can relate to multiple records on the other side, usually through a junction table.

### 6. Database Constraints

Constraints enforce rules at the database level.

Common constraints:

Constraint

Purpose

PRIMARY KEY

Uniquely identifies a row

FOREIGN KEY

Enforces a relationship

NOT NULL

Prevents missing values

UNIQUE

Prevents duplicate values

CHECK

Enforces a condition

DEFAULT

Supplies a value when one is omitted

Example:

CREATE TABLE tickets (
    id BIGINT PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    http_status_code INTEGER
        CHECK (http_status_code BETWEEN 100 AND 599)
);

Why enforce rules in the database if Pydantic already validates input?

Because application-level validation is not the only way data enters a database. Other scripts, services or manual SQL operations may bypass Pydantic.

Database constraints provide an additional integrity boundary.

### 7. What Is PostgreSQL?

PostgreSQL is an open-source relational database management system (RDBMS).

It provides:

SQL querying.

Transactions.

Constraints and relationships.

Indexes.

Concurrency control.

JSON and other data types.

Extensions such as pgvector.

PostgreSQL uses a client-server architecture.

The application connects to a PostgreSQL server, sends queries and receives results.

For ResolveIQ:

FastAPI handles HTTP requests.

SQLAlchemy manages application-side database interaction.

PostgreSQL stores persistent records.

pgvector provides vector storage and similarity-search capabilities.

These are separate responsibilities.

### 8. What Is a Database Transaction?

A transaction is a group of database operations treated as one logical unit.

Transactions are commonly described using ACID properties:

Property

Meaning

Atomicity

All operations succeed together or are rolled back

Consistency

Transactions preserve database constraints and rules

Isolation

Concurrent transactions are controlled to avoid improper interference

Durability

Committed changes persist despite normal process or server failures

Example:

Suppose a ticket submission requires:

Inserting a ticket.

Inserting an associated processing record.

If the first insert succeeds but the second fails, we may not want to leave the database in a partially completed state.

A transaction allows both operations to be committed together or rolled back.

PostgreSQL supports transactions.

### 9. What Are Indexes?

An index is a database structure that helps PostgreSQL locate rows without scanning the entire table.

Without an appropriate index, a query may need to inspect many or all rows.

Example:

CREATE INDEX idx_tickets_api_version
ON tickets(api_version);

This creates an index on api_version.

Indexes can improve read performance, but they also:

Consume storage.

Add overhead to inserts, updates and deletes.

Need maintenance.

We should index columns based on actual query patterns rather than indexing every column.

ResolveIQ will eventually need indexes for metadata filters and vector similarity searches.

### 10. What Is pgvector?

pgvector is a PostgreSQL extension that adds vector data types and vector similarity-search capabilities.

An embedding is a numerical representation of text.

For example, an embedding model might transform a text chunk into a vector:

"API authentication requires a valid bearer token"
              |
              v
[0.12, -0.34, 0.56, ...]

The actual vector dimension depends on the embedding model.

pgvector allows us to:

Store embeddings in PostgreSQL.

Compare vectors using distance or similarity operators.

Create vector indexes for supported search methods.

Combine vector searches with ordinary SQL filters.

This is important for ResolveIQ because we need both semantic retrieval and metadata filtering.

A conceptual retrieval query will need to:

Compare the ticket embedding with document-chunk embeddings.

Restrict results to the relevant API version.

Restrict results to documents valid at the incident timestamp.

Return the most relevant eligible chunks.

Important: Vector similarity alone does not establish that a document is temporally valid. We must enforce validity through database filtering.

### 11. What Is an ORM?

ORM stands for Object-Relational Mapping.

An ORM maps database tables and rows to programming-language objects.

Without an ORM, application code may execute SQL directly:

SELECT * FROM tickets WHERE id = 1;

With an ORM, application code can work with Python classes and objects that represent database records.

For example, a Python Ticket class can map to a PostgreSQL tickets table.

The ORM translates application operations into SQL queries and maps returned rows into Python objects.

An ORM does not eliminate SQL. Understanding SQL remains important because the ORM ultimately interacts with the database through SQL statements.

### 12. What Is SQLAlchemy?

SQLAlchemy is a Python SQL toolkit and ORM.

We will use SQLAlchemy 2.0's modern ORM style.

Important concepts:

Engine

The engine is the central SQLAlchemy object responsible for managing database connectivity. It provides access to a connection pool.

Connection pool

A pool manages reusable database connections. Reusing connections avoids establishing a new database connection for every query.

Declarative Base

A base class used to define ORM models. Classes inheriting from it can be mapped to database tables.

ORM model

A Python class representing a database table.

Session

A session manages ORM interactions and tracks changes to mapped objects. It is commonly used to query, add, update and delete records.

A session is not the same as a database connection. It uses connections as needed and manages a unit of work.

Commit

Persists pending transaction changes to the database.

Rollback

Reverses uncommitted changes in the current transaction.

Close

Releases session resources. Connections can return to the pool.

### 13. SQLAlchemy 2.0 ORM Example

A simplified example:

from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Ticket(Base):
    __tablename__ = "tickets"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(150))

Explanation:

Base is the declarative base for ORM models.

Ticket represents the tickets table.

__tablename__ specifies the database table name.

Mapped[int] describes the mapped Python attribute type.

mapped_column() configures the corresponding database column.

This example defines a mapping. It does not automatically create the table in the database.

Database schema creation and modification should be managed deliberately.

### 14. What Is a SQLAlchemy Session?

A session provides the interface for ORM operations.

Conceptual example:

ticket = Ticket(title="Authentication failure")

session.add(ticket)
session.commit()

session.add() places the object in the session's unit of work.

session.commit() commits the transaction.

After a successful commit, the inserted record is persisted.

If an operation fails before commit, the application may need to call session.rollback().

A session should not be shared concurrently across unrelated requests or threads. In a typical synchronous FastAPI application, each request gets its own session lifecycle.

### 15. What Is Alembic?

Alembic is a database migration tool commonly used with SQLAlchemy.

A migration describes a change to the database schema.

For example:

Creating a table.

Adding a column.

Changing a constraint.

Adding an index.

Removing an obsolete column.

Why not simply modify ORM models and recreate the database?

Because a real application may already contain important data. Recreating the database can destroy it.

Migrations provide a controlled way to evolve the schema over time.

A migration typically has:

An upgrade() operation.

A downgrade() operation.

upgrade() applies the schema change. downgrade() attempts to reverse it.

Alembic can compare SQLAlchemy metadata with the database and generate candidate migrations, but generated migrations must be reviewed before applying them.

### 16. Database Access in FastAPI

A typical request flow:

HTTP request
     |
     v
FastAPI route
     |
     v
Database session dependency
     |
     v
Application/service logic
     |
     v
SQLAlchemy ORM
     |
     v
PostgreSQL

FastAPI dependencies can manage the session lifecycle.

A common pattern is:

Create a session for the request.

Inject it into the endpoint or service.

Perform database operations.

Commit or roll back as appropriate.

Close the session when the request finishes.

The database session should not remain open indefinitely.

### 17. Synchronous vs Asynchronous Database Access

SQLAlchemy supports both synchronous and asynchronous database APIs.

Synchronous access

Uses ordinary blocking function calls.

Easier to understand initially.

Appropriate for a straightforward synchronous FastAPI implementation.

Asynchronous access

Uses async and await.

Can avoid blocking the event loop while waiting for database I/O.

Requires an asynchronous driver and correct async session handling.

Using async def does not automatically make blocking database calls asynchronous.

For the initial ResolveIQ MVP, we should prefer a consistent synchronous SQLAlchemy implementation unless there is a concrete reason to introduce asynchronous database access.

Avoid mixing synchronous sessions and asynchronous sessions casually.

### 18. How These Components Fit Together in ResolveIQ

Component

Responsibility

FastAPI

HTTP API and request handling

Pydantic

Input and output validation

SQLAlchemy

Python-side database interaction

PostgreSQL

Persistent relational storage

pgvector

Embedding storage and vector similarity search

Alembic

Database schema migrations

These components solve different problems. They are not interchangeable.

### 19. Important ResolveIQ Data-Modelling Considerations

We expect to store at least three main categories of data:

Documents

Document identity and source.

API version applicability.

Validity start and end timestamps.

Document-level metadata.

Chunks

A reference to the source document.

Chunk text.

Chunk position or sequence.

Embedding vector.

Relevant metadata for retrieval.

Tickets

Incident title and description.

API version.

Incident timestamp.

Optional endpoint, status code and environment.

Eventually, processing status and diagnosis information.

A document and its chunks should not be treated as interchangeable.

A document represents the source material. A chunk is a smaller retrieval unit derived from that document.

The validity metadata must be grounded in the source material. We must not invent validity dates merely to make temporal filtering appear functional.

### 20. Interview Questions

Q1. What is the difference between a relational database and a non-relational database?

A relational database organises structured data into tables with defined relationships and constraints. Non-relational databases use other data models, such as document, key-value, graph or wide-column structures.

Q2. What is a primary key?

A primary key uniquely identifies each row in a table. It must be unique and non-null.

Q3. What is a foreign key?

A foreign key references a key in another table and enforces referential integrity between related records.

Q4. What is the difference between a primary key and a unique constraint?

Both enforce uniqueness. A primary key uniquely identifies a row and cannot be null. A table has one primary key constraint, although it may be composite, and can have multiple unique constraints.

Q5. What are ACID properties?

Atomicity, Consistency, Isolation and Durability. They describe important transaction guarantees.

Q6. What is an index, and what is its trade-off?

An index accelerates suitable queries but consumes storage and adds overhead to writes and maintenance.

Q7. What is an ORM?

An ORM maps relational database structures to programming-language objects, allowing developers to interact with database records through object-oriented code.

Q8. Does SQLAlchemy eliminate the need to understand SQL?

No. SQLAlchemy generates and executes SQL. Understanding SQL is necessary for designing efficient queries, diagnosing performance problems and understanding ORM behaviour.

Q9. What is the difference between an engine and a session in SQLAlchemy?

The engine manages database connectivity and the connection pool. A session manages ORM interactions and the unit of work for database operations.

Q10. What is the difference between commit and rollback?

Commit persists the transaction's changes. Rollback reverses uncommitted changes in the current transaction.

Q11. What is Alembic?

Alembic is a database migration tool used to manage and version schema changes in SQLAlchemy-based applications.

Q12. What is pgvector?

pgvector is a PostgreSQL extension that supports storing vectors and performing similarity searches.

Q13. Why use PostgreSQL with pgvector instead of a separate vector database?

It allows relational records, metadata and embeddings to live in one database. This simplifies the initial architecture and allows SQL filters to be combined with vector retrieval. A dedicated vector database may become appropriate if scale or workload requirements justify it.

Q14. Why is vector similarity not enough for ResolveIQ?

A semantically similar document may not have been valid at the time of the incident. We must apply API-version and valid-time constraints independently of similarity ranking.

Q15. Why should each FastAPI request have an appropriately scoped database session?

It prevents sessions from being shared across unrelated requests, provides a controlled transaction lifecycle and ensures resources are released.

Q16. What is the difference between synchronous and asynchronous database access?

Synchronous calls block while waiting for I/O. Asynchronous calls allow the event loop to perform other work while waiting, provided the driver and session operations are genuinely asynchronous.

### 21. Practical Knowledge Checklist

Explain tables, rows, columns and schemas.

Understand primary keys and foreign keys.

Explain one-to-many and many-to-many relationships.

Understand SQL SELECT, INSERT, UPDATE and DELETE.

Explain database constraints.

Explain transactions and ACID.

Understand indexes and their trade-offs.

Explain PostgreSQL's client-server architecture.

Explain what pgvector adds to PostgreSQL.

Understand embeddings and vector similarity.

Explain ORM and SQLAlchemy.

Distinguish engine, connection pool and session.

Understand commit, rollback and session lifecycle.

Explain Alembic migrations.

Understand synchronous versus asynchronous database access.

Explain how SQL filtering and vector search work together in ResolveIQ. 

### Practical Understanding — Project Milestone 1.7 — Kubernetes-Aware Ticket Schema: Understanding Record

**Concepts understood**

1. **Cluster version vs API group/version**
   - Cluster version identifies the Kubernetes release running in the cluster, such as `1.28`.
   - API group/version identifies the version of a particular Kubernetes API, such as `flowcontrol.apiserver.k8s.io/v1beta2`.
   - These represent different dimensions and must not be treated as interchangeable.

2. **Why both cluster version and incident date are required**
   - Cluster version establishes which release-specific API behaviour applies.
   - Incident date establishes the historical context for selecting documentation and lifecycle evidence.
   - Using only one field leaves important context missing and can produce an incorrect diagnosis.

3. **Evidence-based diagnosis**
   - An observed API failure does not establish that the API was removed.
   - ResolveIQ must verify that removal or deprecation evidence applies to the reported cluster version and incident date.
   - Other causes, including permissions, configuration, connectivity and invalid resource definitions, must remain possible until supported evidence narrows the cause.

**Key engineering principle:** An incident symptom is not proof of its cause. ResolveIQ must distinguish observed behaviour from evidence-supported diagnosis.

**Understanding check:** 3/3 questions answered correctly, with minor terminology refinements.


# Milestone 1.8 — Database Fundamentals

**Status:** Foundational concepts studied; database implementation not yet completed.

## 1. Why ResolveIQ needs a database

ResolveIQ must store and retrieve several kinds of information:

- Original documentation sources and their metadata.
- Historical revisions of those sources.
- Document chunks created during ingestion.
- Embeddings representing the semantic meaning of chunks.
- Temporal validity information used to determine whether a chunk was applicable when an incident occurred.
- Incoming support tickets and their metadata.

This information has relationships. For example, one documentation source can have several revisions, and each revision can produce many chunks.

A database gives us a structured, persistent way to store this information and retrieve it reliably.

For ResolveIQ, PostgreSQL is proposed as the primary relational database. The `pgvector` extension will eventually allow PostgreSQL to store and search vector embeddings alongside relational data.

The database is not just a place to store text. It is part of the system's correctness boundary. If temporal metadata, revision relationships, or source references are stored incorrectly, retrieval may return evidence that was not valid at the time of the incident.

## 2. What is a relational database?

A relational database stores information in tables. Tables contain rows and columns.

Consider a simplified `documents` table:

| id | title                         | source_type   |
| -- | ----------------------------- | ------------- |
| 1  | Kubernetes Deprecation Guide  | documentation |
| 2  | Kubernetes Deprecation Policy | documentation |

Each row represents one record. Each column represents an attribute of that record.

Important terminology:

- **Table:** A collection of related records.
- **Row / Record:** One individual entry in a table.
- **Column / Field:** One property stored for each record.
- **Schema:** The defined structure of the database, including tables, columns, data types, constraints, and relationships.
- **Database:** The organized collection of stored data and its database objects.

A relational database is useful when information has clear relationships and requires structured querying, integrity constraints, and transactions.

### 2.1 Why not store everything in one large table?

Imagine storing the source document title, URL, revision information, chunk text, embedding, and validity dates in a single table.

If a document contains 100 chunks, its title and URL might be repeated 100 times. This creates several problems:

- Redundant data.
- More storage than necessary.
- Inconsistent values if one repeated field is updated but others are not.
- Difficulty representing a source that has multiple revisions.
- More complicated updates and deletions.

Relational database design separates different entities into appropriate tables and connects them through keys.

This is one reason ResolveIQ separates source identity, document revisions, and chunks.

## 3. Primary keys and foreign keys

### 3.1 Primary key

A primary key uniquely identifies a row in a table.

For example:

```sql
CREATE TABLE documents (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title TEXT NOT NULL,
    source_url TEXT NOT NULL
);
```

Here, `id` is the primary key.

A primary key:

- Must uniquely identify each row.
- Cannot contain `NULL`.
- Provides a stable identifier for referencing a record.
- Is commonly backed by a database index.

A primary key does not necessarily need to be an integer. UUIDs are another common choice.

### 3.2 Foreign key

A foreign key establishes a relationship between records in different tables.

For example:

```sql
CREATE TABLE document_revisions (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    document_id BIGINT NOT NULL,
    content_hash CHAR(64) NOT NULL,

    CONSTRAINT fk_revision_document
        FOREIGN KEY (document_id)
        REFERENCES documents(id)
);
```

`document_id` references `documents.id`.

This means a revision must refer to an existing document, unless the relationship is deliberately configured otherwise.

Foreign keys help enforce referential integrity. They prevent a revision from referencing a document that does not exist.

### 3.3 Why this matters in ResolveIQ

The intended relationships are:

- One document can have multiple revisions.
- One revision can have multiple chunks.
- Every revision belongs to one document.
- Every chunk belongs to one revision.

For example:

```text
Document: Kubernetes Deprecation Guide
    |
    |-- Revision A
    |      |-- Chunk 1
    |      |-- Chunk 2
    |      |-- Chunk 3
    |
    |-- Revision B
           |-- Chunk 1
           |-- Chunk 2
           |-- Chunk 3
```

If the source changes, ResolveIQ should be able to preserve the earlier revision and associate its chunks with that revision.

The foreign-key relationships make this structure explicit.

## 4. One-to-many relationships

A one-to-many relationship means that one record in a parent table can be associated with multiple records in a child table.

Examples in ResolveIQ:

| Parent             | Child              | Relationship |
| ------------------ | ------------------ | ------------ |
| documents          | document_revisions | One-to-many  |
| document_revisions | document_chunks    | One-to-many  |

Suppose there are 10 source documents, each with 2 revisions, and each revision produces 50 chunks.

The resulting record counts would be:

- `documents`: 10 records.
- `document_revisions`: 20 records.
- `document_chunks`: 1,000 records.

The child records use foreign keys to identify their parent.

A one-to-many relationship is not the same as duplicating the parent record. The parent is stored once, while multiple child rows reference it.

### 4.1 Why not directly connect chunks to documents?

We could create a `document_chunks` table with a `document_id` foreign key.

However, that would not clearly identify which historical revision produced a chunk.

Connecting chunks to `document_revisions` provides a more precise lineage:

```text
document_chunks.revision_id
        |
        v
document_revisions.id
        |
        v
document_revisions.document_id
        |
        v
documents.id
```

This allows ResolveIQ to trace a retrieved chunk back to the exact captured revision and its original source.

## 5. Basic SQL concepts

SQL stands for Structured Query Language. It is used to define, retrieve, insert, update, and delete relational data.

### 5.1 SELECT — retrieving data

```sql
SELECT id, title, source_url
FROM documents;
```

This retrieves selected columns from the `documents` table.

### 5.2 INSERT — adding data

```sql
INSERT INTO documents (title, source_url)
VALUES (
    'Kubernetes Deprecation Guide',
    'https://kubernetes.io/docs/reference/using-api/deprecation-guide/'
);
```

This inserts a new document record.

### 5.3 UPDATE — modifying data

```sql
UPDATE documents
SET title = 'Updated Kubernetes Deprecation Guide'
WHERE id = 1;
```

The `WHERE` condition matters. Without it, the update could affect every row.

### 5.4 DELETE — removing data

```sql
DELETE FROM documents
WHERE id = 1;
```

Deletion should be handled carefully when foreign-key relationships exist. The database may reject the operation if child records still reference the parent, depending on the configured constraint behaviour.

For historical documentation, deleting old revisions may be undesirable because they can be necessary for incident diagnosis.

### 5.5 WHERE — filtering records

```sql
SELECT *
FROM document_chunks
WHERE revision_id = 3;
```

`WHERE` restricts which rows are returned.

ResolveIQ will need filtering by metadata such as:

- Revision ID.
- API group/version.
- Kubernetes version applicability.
- Validity start date.
- Validity end date.

The exact temporal and version-aware retrieval query will be designed and implemented separately. It must not be replaced by a generic vector similarity query.

### 5.6 JOIN — combining related tables

A JOIN combines rows from related tables.

For example:

```sql
SELECT
    documents.title,
    document_revisions.id AS revision_id,
    document_chunks.chunk_index,
    document_chunks.content
FROM document_chunks
JOIN document_revisions
    ON document_chunks.revision_id = document_revisions.id
JOIN documents
    ON document_revisions.document_id = documents.id;
```

This query follows the foreign-key relationships to retrieve chunk content along with its revision and source title.

A JOIN does not necessarily mean that the database physically stores the tables together. It combines related records as part of query execution.

### 5.7 Why SQL matters even when using SQLAlchemy

SQLAlchemy is an abstraction over database operations, not a replacement for understanding relational databases.

When using SQLAlchemy, you still need to understand:

- Which tables are involved.
- How records are related.
- What query is being executed.
- Whether a query creates a JOIN.
- Whether filtering happens in the database or in Python.
- Whether an index can help the query.
- Whether a transaction is required.

Understanding SQL makes it easier to debug ORM behaviour and investigate slow queries.

## 6. PostgreSQL

PostgreSQL is an open-source relational database management system (RDBMS).

It provides:

- Relational tables and constraints.
- SQL querying.
- Transactions.
- Indexes.
- Concurrent access.
- Data types and validation.
- Extensibility through extensions.
- Reliability features such as write-ahead logging and crash recovery.

### 6.1 Database versus database management system

These terms are related but not identical.

- A **database** is the organized collection of stored information and database objects.
- A **database management system** is the software responsible for storing, querying, protecting, and managing databases.

PostgreSQL is a database management system. A ResolveIQ database created and managed by PostgreSQL will contain the project's tables and data.

### 6.2 Why PostgreSQL for ResolveIQ?

ResolveIQ needs both structured metadata and vector search.

PostgreSQL is a suitable choice because it can store:

- Document and revision records.
- Chunk text.
- Version and date metadata.
- Ticket records.
- Vector embeddings through `pgvector`.

This allows relational filtering and vector search to operate within one database system.

It also provides constraints and transactions that help maintain data consistency.

### 6.3 PostgreSQL is not the same as pgvector

PostgreSQL is the database system.

`pgvector` is a PostgreSQL extension that adds vector data types and vector similarity search capabilities.

They serve different roles:

| Technology | Responsibility                                              |
| ---------- | ----------------------------------------------------------- |
| PostgreSQL | Relational storage, SQL, constraints, transactions, indexes |
| pgvector   | Vector storage and similarity-search operations             |
| SQLAlchemy | Python-side database toolkit and ORM                        |
| Alembic    | Database schema migration management                        |

Installing PostgreSQL alone does not automatically provide vector search. The pgvector extension must be available and enabled in the database environment.

## 7. What is a vector embedding?

An embedding is a numerical representation of content, commonly represented as a list of floating-point numbers.

For example, a text embedding might look conceptually like this:

```python
embedding = [0.12, -0.45, 0.87, 0.31, ...]
```

The actual number of dimensions depends on the embedding model.

An embedding model maps text into a vector space. Texts with related semantic meaning may be represented by vectors that are closer under a chosen similarity or distance measure.

For ResolveIQ:

- A documentation chunk is converted into an embedding.
- A support ticket or retrieval query is converted into an embedding using a compatible embedding model.
- The system compares the query vector with stored chunk vectors.
- Similar chunks can be retrieved as candidate evidence.

An embedding is not a complete explanation of the original text. It is a numerical representation used for similarity search. The original chunk text must remain available so that the LLM can inspect actual evidence and citations can point to the source.

### 7.1 Why not use only keyword search?

Keyword search is useful when a query contains exact terms, identifiers, or API names.

For example:

```text
policy/v1beta1
```

A keyword search can be effective for locating that exact API identifier.

Semantic search can help when a ticket describes a problem differently from the wording used in documentation.

For example, a ticket may say:

```text
My deployment stopped working after upgrading the cluster.
```

The relevant documentation may discuss an API version being removed.

The wording differs, but the underlying meaning may be related.

These approaches have different strengths. ResolveIQ may later use hybrid retrieval, combining keyword and vector search. That is a later enhancement, not something to claim as implemented now.

## 8. pgvector

`pgvector` is an open-source PostgreSQL extension for storing and searching vector embeddings.

It adds a vector data type and supports distance operations and vector indexes.

Conceptual example:

```sql
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE example_chunks (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    content TEXT NOT NULL,
    embedding VECTOR(3)
);
```

`VECTOR(3)` is only a small illustrative example. The actual embedding dimension must match the selected embedding model.

### 8.1 Vector similarity

A vector search compares the query embedding with stored embeddings using a distance or similarity measure.

Common measures include:

- **L2 distance:** Euclidean distance between vectors.
- **Cosine distance:** Measures the difference in direction between vectors.
- **Inner product:** Measures the dot product of two vectors.

The correct operator and index configuration depend on the chosen metric and embedding model.

Do not assume that every embedding model or search setup should use the same metric. The model's documentation and the retrieval design should guide this choice.

### 8.2 Conceptual vector query

A simplified query may look like:

```sql
SELECT
    id,
    content
FROM example_chunks
ORDER BY embedding <=> '[0.1, 0.2, 0.3]'
LIMIT 5;
```

The `<=>` operator is used by pgvector for cosine distance.

This is only an illustrative query. It is not the final ResolveIQ retrieval query.

### 8.3 Vector indexes

Without a suitable index, a vector search may need to compare the query vector against a large number of stored vectors.

pgvector supports approximate nearest-neighbour indexes, including:

- **HNSW:** Hierarchical Navigable Small World graph index.
- **IVFFlat:** Inverted File index with flat vector lists.

Approximate search trades some recall or exactness for faster retrieval. Index selection depends on corpus size, latency requirements, memory, update patterns, and retrieval quality.

For a small initial corpus, a sequential scan may be adequate. Do not add a complex index before measuring the need.

### 8.4 Why vector similarity alone is unsafe for ResolveIQ

A semantically similar document may be historically invalid for the incident.

For example:

- A ticket concerns a Kubernetes 1.24 cluster.
- A chunk discusses an API change introduced in a later release.
- The chunk is semantically relevant to the ticket.
- But the change may not have applied to the cluster or incident date.

A vector search can retrieve the chunk because of semantic similarity. It does not inherently understand the historical validity of the evidence.

ResolveIQ must combine semantic retrieval with deterministic metadata constraints.

Conceptually:

```text
Ticket
  |
  v
Create query embedding
  |
  v
Retrieve semantically relevant chunks
  |
  v
Apply version and incident-date constraints
  |
  v
Evaluate evidence
  |
  v
Diagnosis or abstention
```

The actual implementation must make sure temporal and version constraints are applied in the database query or otherwise enforced before evidence is used for diagnosis. Retrieving arbitrary results and relying on the LLM to ignore invalid evidence is not sufficient.

## 9. SQLAlchemy

SQLAlchemy is a Python SQL toolkit and Object Relational Mapper (ORM).

It allows Python applications to interact with relational databases using Python objects and SQL expressions.

Without an ORM, an application can execute SQL directly:

```python
cursor.execute(
    "SELECT id, title FROM documents WHERE id = %s",
    (document_id,),
)
```

With SQLAlchemy ORM, we can define Python classes representing database tables and work with mapped objects.

Conceptual example:

```python
from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Document(Base):
    __tablename__ = "documents"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
```

This maps the `Document` Python class to the `documents` database table.

The class definition describes the mapping. It does not, by itself, guarantee that the corresponding table has been created in the database.

Database schema creation and change management will be handled through migrations.

### 9.1 ORM versus raw SQL

| Raw SQL                                         | SQLAlchemy ORM                                     |
| ----------------------------------------------- | -------------------------------------------------- |
| Directly expresses SQL operations               | Uses Python mappings and SQL expression constructs |
| Gives explicit control over SQL                 | Can reduce repetitive mapping and persistence code |
| Requires manual result handling                 | Maps rows to Python objects                        |
| Useful for complex or database-specific queries | Useful for application-level entity management     |

SQLAlchemy also supports Core, which provides SQL expression construction without requiring ORM-mapped entities.

An engineering application can use both ORM and SQL expressions. ORM use does not mean SQL knowledge is unnecessary.

### 9.2 What happens internally?

At a high level:

1. Python code creates or modifies mapped objects.
2. SQLAlchemy tracks changes to those objects within a session.
3. When a flush occurs, SQLAlchemy generates SQL statements for pending changes.
4. The database executes those statements.
5. The transaction is committed or rolled back.
6. SQLAlchemy synchronizes the session's state with the database result as appropriate.

The exact SQL generated depends on the operations and mapping configuration.

This distinction matters: changing a Python object is not always the same thing as immediately writing a row to the database.

## 10. SQLAlchemy sessions

A SQLAlchemy `Session` manages a unit of work with the database. It is commonly used to:

- Track ORM objects.
- Execute queries.
- Stage inserts, updates, and deletes.
- Flush changes to the database.
- Participate in transactions.
- Commit or roll back work.

A session is not the database itself and should not be treated as a global application-wide object shared indiscriminately between requests.

### 10.1 Basic session lifecycle

Conceptually:

```python
with Session(engine) as session:
    document = Document(title="Kubernetes Deprecation Guide")
    session.add(document)
    session.commit()
```

The session is opened, an object is added, and the transaction is committed. The context manager closes the session when the block finishes.

Production code must also handle failures and transaction rollback correctly.

### 10.2 Session versus connection

These terms should not be confused:

- A **database connection** represents communication with the database.
- A **SQLAlchemy Session** manages ORM state and transactional work.
- An **Engine** is SQLAlchemy's central database interface and connection-pool manager.

A session typically obtains a connection from the engine when database work is required. It does not mean that the application must create a completely new physical database connection for every operation.

### 10.3 Why session lifecycle matters in FastAPI

FastAPI handles multiple requests. A database session should generally be scoped to an appropriate unit of work, often one request.

A common pattern is to provide a session using a dependency:

```python
from collections.abc import Generator

from sqlalchemy.orm import Session


def get_db_session() -> Generator[Session, None, None]:
    with SessionLocal() as session:
        yield session
```

This is a simplified illustration. The actual project implementation must define `SessionLocal`, the engine, error handling, and transaction boundaries correctly.

Avoid:

- One global mutable session shared by all requests.
- Sessions that remain open indefinitely.
- Committing after every individual field change without considering the unit of work.
- Swallowing database exceptions.
- Assuming a successful Python object mutation means the database commit succeeded.

## 11. Transactions and ACID

A transaction is a group of database operations treated as one logical unit of work.

For example, creating a document revision and inserting its metadata may involve multiple SQL statements. If one required operation fails, we may want the entire database transaction to roll back.

A transaction has four widely known properties: ACID.

### 11.1 Atomicity

All operations in a transaction succeed together, or the transaction is rolled back.

Example:

```text
Insert revision record
Insert chunk records
Commit
```

If an error occurs before commit, the database transaction can be rolled back so partial database changes are not left committed.

### 11.2 Consistency

A transaction should preserve defined database constraints and rules.

For example:

- A chunk must reference an existing revision.
- A required field cannot be NULL.
- A primary key must be unique.

Consistency does not mean that the database automatically understands the business meaning of every field. Application validation and carefully designed constraints are still necessary.

### 11.3 Isolation

Concurrent transactions should not interfere in ways that violate the configured isolation guarantees.

PostgreSQL supports multiple transaction isolation levels. The default is Read Committed.

Isolation level affects what a transaction can observe when other transactions are modifying data.

### 11.4 Durability

Once a transaction is committed successfully, the database is responsible for preserving the committed changes according to its durability guarantees and configuration.

### 11.5 Why transactions matter in ResolveIQ

Consider storing a revision and its chunks:

1. Insert a `document_revisions` row.
2. Insert 50 `document_chunks` rows.
3. Commit the transaction.

If chunk insertion fails, we generally do not want a committed revision that appears complete but has only some of its expected chunks.

A database transaction can make the database-side operations atomic.

However, this does not automatically make operations across PostgreSQL and Amazon S3 atomic. S3 is a separate service. That cross-service consistency problem must be handled explicitly.

## 12. Database indexes

An index is a data structure that helps the database find records more efficiently for supported query patterns.

Without an appropriate index, PostgreSQL may need to scan many rows to locate matching records.

For example:

```sql
CREATE INDEX idx_revisions_document_id
ON document_revisions(document_id);
```

This index can help queries that filter or join using `document_id`.

Indexes are not free:

- They consume storage.
- They require maintenance when relevant rows change.
- They can slow down writes.
- An index may not help a query if its structure does not match the query pattern.

Primary keys and unique constraints generally create supporting indexes automatically in PostgreSQL.

Do not add indexes blindly. Choose them based on expected query patterns and verify with query plans.

### 12.1 EXPLAIN

PostgreSQL's `EXPLAIN` command shows the query plan chosen by the database.

For example:

```sql
EXPLAIN
SELECT *
FROM document_revisions
WHERE document_id = 10;
```

It can help determine whether PostgreSQL expects to use a sequential scan or an index scan, among other plan details.

`EXPLAIN ANALYZE` executes the query and reports actual execution information. Use it thoughtfully because it really runs the query.

A good backend engineer should be able to investigate query performance rather than assuming that an ORM or an index automatically makes a query fast.

## 13. Amazon S3 and PostgreSQL have different responsibilities

ResolveIQ uses two different storage responsibilities:

### PostgreSQL

Intended to store:

- Document identity and metadata.
- Revision metadata.
- Chunk text.
- Embeddings.
- Validity metadata.
- Ticket records.
- References to original stored objects.

### Amazon S3

Intended to store original source-document files or captured document artifacts.

This separates original file storage from structured application data.

The database still stores chunk text and embeddings because retrieval needs to search and return those records efficiently.

### 13.1 Why not store everything in PostgreSQL?

PostgreSQL can store binary or text content. Storing original files in PostgreSQL is technically possible.

However, using object storage for original documents can provide:

- A storage system designed for objects and files.
- Independent scaling of original file storage.
- Separation between document artifacts and database records.
- S3 versioning capabilities.
- A database focused on structured metadata and retrieval.

This does not mean that moving original files to S3 automatically makes SQL or vector queries faster. Retrieval performance depends on the database query, indexes, filtering, data size, and execution plan.

### 13.2 Why not store everything in S3?

S3 is object storage, not a relational database.

It is not a direct replacement for PostgreSQL when the application needs:

- Relational joins.
- Foreign-key constraints.
- SQL filtering.
- Transactions over related records.
- Vector similarity search through pgvector.

S3 and PostgreSQL solve different problems.

### 13.3 Cross-service consistency

A PostgreSQL transaction cannot ordinarily include an S3 upload as part of the same ACID transaction.

For example:

1. Upload a document to S3.
2. Insert its metadata into PostgreSQL.
3. The database insert fails.

Now the S3 object exists, but the database has no corresponding record.

The reverse order can also create problems: the database row may exist even though the S3 upload failed.

The application must handle these partial-failure cases.

Possible techniques include:

- Upload first, then insert metadata; if the database operation fails, retry or clean up the unreferenced object.
- Track processing states so incomplete operations can be detected and retried.
- Use idempotent operations so retries do not create inconsistent duplicates.
- Run reconciliation jobs to detect missing objects or orphaned records.

We should implement only the level of reliability required for the MVP, but must not pretend that S3 and PostgreSQL share a single transaction.

## 14. Milestone 1.8 — Interview questions

### Basic

**Q1. What is a relational database?**

A relational database stores structured data in tables consisting of rows and columns. Relationships between tables can be represented through keys, and SQL is used to query and manage the data.

**Q2. What is a primary key?**

A primary key uniquely identifies a row in a table. It must be unique and cannot be NULL.

**Q3. What is a foreign key?**

A foreign key references a key in another table and establishes a relationship. It helps enforce referential integrity.

**Q4. What is a one-to-many relationship?**

One record in a parent table can be associated with multiple records in a child table. In ResolveIQ, one document can have multiple revisions.

**Q5. What is PostgreSQL?**

PostgreSQL is an open-source relational database management system that provides SQL, transactions, constraints, indexes, and extensibility.

**Q6. What is pgvector?**

pgvector is a PostgreSQL extension that enables vector storage and similarity search inside PostgreSQL.

### Intermediate

**Q7. Why did ResolveIQ choose PostgreSQL rather than a standalone vector database?**

The application needs relational metadata, revision relationships, temporal constraints, and vector retrieval. PostgreSQL with pgvector can support these in one database system, reducing the number of database technologies required for the MVP.

A standalone vector database could be considered if retrieval scale or operational requirements later justify it.

**Q8. What is an ORM?**

An Object Relational Mapper maps database tables and records to programming-language objects. SQLAlchemy provides ORM capabilities for Python and also supports SQL expression construction.

**Q9. Does SQLAlchemy remove the need to understand SQL?**

No. SQLAlchemy generates and executes SQL. Understanding SQL is necessary to reason about joins, filtering, transactions, query plans, and performance.

**Q10. What is a SQLAlchemy Session?**

A Session manages ORM object state and database operations within a unit of work. It tracks changes, executes queries, flushes changes, and participates in transactions.

**Q11. What is a transaction?**

A transaction is a group of database operations treated as one logical unit. It can be committed or rolled back.

**Q12. Explain ACID.**

- Atomicity: all operations succeed together or are rolled back.
- Consistency: constraints and defined rules remain satisfied.
- Isolation: concurrent transactions follow the configured isolation guarantees.
- Durability: committed changes are preserved according to database guarantees.

**Q13. What is a database index?**

An index is a data structure that helps the database locate records efficiently for supported query patterns. It consumes storage and adds write-maintenance overhead.

**Q14. What is the difference between PostgreSQL and pgvector?**

PostgreSQL is the relational database management system. pgvector is an extension that adds vector types and vector similarity operations.

### Advanced and scenario-based

**Q15. Why is vector similarity insufficient for historical incident diagnosis?**

Vector similarity measures semantic closeness, not historical validity. A chunk can be highly relevant in meaning but invalid for the reported cluster version or incident date. ResolveIQ must apply deterministic version and temporal constraints before using evidence for diagnosis.

**Q16. What happens if a SQLAlchemy Session is shared across multiple requests?**

A Session maintains mutable ORM state and transaction context. Sharing it indiscriminately across concurrent requests can cause state interference and unsafe transaction behaviour. Sessions should be scoped to an appropriate unit of work, commonly one request.

**Q17. Why can adding indexes make writes slower?**

Indexes must be maintained when indexed data changes. More indexes can increase storage and write overhead. An index should be justified by query patterns and measured performance.

**Q18. How would you investigate a slow SQL query?**

Inspect the SQL, check filters and joins, review available indexes, use `EXPLAIN` or `EXPLAIN ANALYZE`, and examine the query plan and actual execution behaviour. Avoid assuming the ORM is responsible without evidence.

**Q19. Can PostgreSQL and S3 participate in one normal ACID transaction?**

No. They are separate systems and do not share a normal PostgreSQL transaction. The application needs explicit handling for partial failures, retries, idempotency, and reconciliation.

**Q20. Why does ResolveIQ keep original documents in S3 but chunks and embeddings in PostgreSQL?**

S3 is intended for original document artifacts. PostgreSQL is intended for structured metadata, relational relationships, chunks, embeddings, and retrieval. This separates storage responsibilities without moving retrieval data away from the database.

---

# Milestone 1.9 — ResolveIQ Database Schema Design

**Status:** Proposed logical schema; not yet implemented or verified in PostgreSQL.

## 1. What is database schema design?

Database schema design is the process of deciding how application data will be organized and related.

It includes decisions about:

- Tables and their responsibilities.
- Columns and data types.
- Primary keys and foreign keys.
- Relationships.
- Constraints.
- Nullability.
- Indexes.
- Data lifecycle and retention.
- How the schema supports application queries.

A good schema should represent the application's domain clearly and make important correctness rules enforceable.

For ResolveIQ, schema design must support historical documentation revisions and evidence valid at a particular incident date.

## 2. Identify the main entities

Before writing SQLAlchemy models, identify the major entities in the system.

The proposed Phase 1 design has four main relational entities:

1. `documents`
2. `document_revisions`
3. `document_chunks`
4. `tickets`

These represent different concepts and should not be merged without a strong reason.

### 2.1 Documents

A document represents the identity of a documentation source.

Example:

```text
Kubernetes Deprecation Guide
```

It represents the logical source, not one particular captured version of its contents.

Potential fields:

| Field       | Purpose                                              |
| ----------- | ---------------------------------------------------- |
| id          | Unique document identifier                           |
| title       | Human-readable source title                          |
| source_url  | Original public source URL                           |
| source_type | Documentation, changelog, or another source category |
| license     | Known licence information                            |
| attribution | Attribution information required for the source      |
| created_at  | When the source record was created                   |

The document record should remain the logical identity of the source even when its content changes.

### 2.2 Document revisions

A document revision represents a particular captured state of a source.

Suppose the Kubernetes deprecation guide changes over time.

```text
Document: Kubernetes Deprecation Guide

Revision A:
    Captured content from an earlier point in time

Revision B:
    Captured content after the source changed
```

These should be represented as separate revision records.

Potential fields:

| Field               | Purpose                                          |
| ------------------- | ------------------------------------------------ |
| id                  | Unique revision identifier                       |
| document_id         | Foreign key to documents                         |
| content_hash        | Fingerprint of the captured content              |
| source_published_at | Publication time, if reliably available          |
| ingested_at         | When ResolveIQ captured or ingested the revision |
| object_key          | S3 key identifying the stored source artifact    |
| created_at          | Database record creation timestamp               |

`source_published_at` and `ingested_at` represent different events.

- `source_published_at` refers to when the source publisher made the revision available, if that can be established.
- `ingested_at` refers to when ResolveIQ captured or ingested it.

Do not assume that a Git commit timestamp, page modification date, and actual publication date always mean the same thing. The source's provenance must be understood.

The revision record allows ResolveIQ to identify which captured content produced a set of chunks.

### 2.3 Document chunks

A document chunk is a segment of a document created during ingestion.

Why chunking?

A documentation source may be too large to send to an LLM as one piece of context. Chunking divides it into smaller segments that can be embedded, retrieved, and passed to the model.

Potential fields:

| Field            | Purpose                                        |
| ---------------- | ---------------------------------------------- |
| id               | Unique chunk identifier                        |
| revision_id      | Foreign key to document_revisions              |
| chunk_index      | Position of the chunk within its revision      |
| content          | Actual text content                            |
| section_title    | Section heading, if available                  |
| embedding        | Vector representation of the chunk             |
| valid_from       | Start of the evidence's applicability interval |
| valid_until      | End of the applicability interval, if known    |
| version metadata | Kubernetes version applicability information   |

A chunk must retain a link to the revision from which it was created.

This is important for traceability. If ResolveIQ retrieves a chunk, it should be possible to identify its source document and exact captured revision.

### 2.4 Tickets

A ticket represents an incoming incident report.

The existing Pydantic ticket schema describes the request data received by the API. A database `tickets` table is a separate persistence concern.

Potential fields include:

| Field              | Purpose                                         |
| ------------------ | ----------------------------------------------- |
| id                 | Unique ticket identifier                        |
| title              | Incident title                                  |
| description        | User's incident description                     |
| cluster_version    | Kubernetes cluster version                      |
| incident_at        | When the incident occurred                      |
| api_group_version  | Relevant Kubernetes API group/version, if known |
| affected_resource  | Affected resource, if known                     |
| affected_endpoint  | Affected endpoint, if known                     |
| http_status_code   | HTTP status code, if available                  |
| environment        | Environment information                         |
| additional_context | Additional ticket details                       |
| created_at         | When the ticket was received                    |

The exact persistence model may differ from the API request schema. API validation and database storage solve related but different problems.

In Phase 1, a ticket does not necessarily need a direct foreign key to every retrieved chunk. Retrieval results can be generated when the ticket is processed. If we later need durable diagnosis history and evidence provenance, we can introduce diagnosis and ticket-evidence tables.

Do not add tables just because they might be useful someday. Add them when the application needs their behaviour.

## 3. Proposed relationships

The core relationships are:

```text
documents
    |
    | 1-to-many
    v
document_revisions
    |
    | 1-to-many
    v
document_chunks


tickets
    |
    | processed by the diagnosis workflow
    v
retrieval and diagnosis
```

Relationally:

```text
documents.id
    |
    | referenced by
    v
document_revisions.document_id


document_revisions.id
    |
    | referenced by
    v
document_chunks.revision_id
```

The `tickets` table is independent in this initial schema proposal.

### 3.1 Why separate documents and revisions?

If the source identity and its changing contents were stored in one table, a later update could overwrite the earlier content.

That would make it difficult to reconstruct what ResolveIQ knew about the source at an earlier point.

Separating source identity from revisions makes the historical structure explicit.

### 3.2 Why separate revisions and chunks?

Chunks are derived from a particular captured revision.

If a source changes, chunking the new content may produce different chunks. The old chunks should remain traceable to the old revision.

This also means that a chunk's source provenance is not inferred from its text. It is represented through a foreign-key relationship.

## 4. Why validity metadata belongs at chunk level

ResolveIQ is designed for historical evidence retrieval.

A document may contain several sections with different applicability periods.

For example, one section might discuss an API that was deprecated in an earlier Kubernetes release, while another section discusses an API removed in a later release.

If we assign one validity interval to the entire document, we risk treating every section as having the same historical applicability.

That can be incorrect.

Chunk-level validity allows individual evidence segments to carry their own applicability information.

However, an important limitation must be understood:

**Chunking does not automatically establish validity.**

Splitting text into chunks does not tell us when a statement became valid or ceased to be valid. Those dates must be derived from reliable source evidence, such as version-specific documentation, release notes, deprecation policies, or other trustworthy historical records.

If a validity date cannot be established reliably, we must not invent one.

## 5. Valid-time intervals

A validity interval describes when a fact or evidence item applies in the real world.

For ResolveIQ, the key question is:

> Was this documentation evidence applicable at the time the incident occurred?

The proposed fields are:

- `valid_from`
- `valid_until`

We should define the interval convention clearly.

For example, use a half-open interval:

```text
[valid_from, valid_until)
```

This means:

- `valid_from` is inclusive.
- `valid_until` is exclusive.
- A `NULL` `valid_until` represents an interval with no known end.

The conceptual validity condition is:

```sql
valid_from <= :incident_at
AND (
    valid_until IS NULL
    OR :incident_at < valid_until
)
```

The condition is important because it avoids treating an item as valid after its end boundary.

### 5.1 Example

Suppose an evidence chunk is valid from 2024-01-01 until 2025-01-01.

Under the half-open convention:

| Incident date | Valid? |
| ------------- | ------ |
| 2023-12-31    | No     |
| 2024-01-01    | Yes    |
| 2024-06-15    | Yes    |
| 2024-12-31    | Yes    |
| 2025-01-01    | No     |

The exact convention must be applied consistently throughout ingestion, storage, retrieval, and tests.

### 5.2 Unknown validity is not the same as unlimited validity

A `NULL` `valid_until` can mean that no end date is currently known or that the interval is intentionally open-ended.

It does not automatically mean that the evidence has been verified as valid forever.

Likewise, if `valid_from` is unknown, we should not silently replace it with an invented date.

The data model and retrieval policy must distinguish known applicability from uncertainty. The exact handling of unknown dates is a retrieval-policy decision that must be designed before implementation.

## 6. Kubernetes version applicability

Incident date alone is not sufficient for every diagnosis.

The ticket also contains the Kubernetes cluster version.

A document chunk may apply only to particular Kubernetes versions.

For example, a source may describe an API removal beginning with a particular Kubernetes release.

ResolveIQ needs to determine whether the reported cluster version falls within the applicability of the evidence.

The schema may eventually represent this through structured version bounds or another normalized version-applicability model.

Do not assume Kubernetes versions can be safely compared as arbitrary strings.

For example, string comparison is not a reliable general-purpose version comparison method:

```python
"1.9" > "1.10"
```

Lexicographic string ordering can produce misleading results.

A proper Kubernetes version parser/comparator or a carefully defined normalized representation is required.

The exact version model must be chosen based on the sources and retrieval requirements.

## 7. Content hashes

A content hash is a fixed-length fingerprint calculated from content using a hash function.

For example, SHA-256 produces a 256-bit digest, commonly represented as 64 hexadecimal characters.

Conceptually:

```python
import hashlib

content = b"Example Kubernetes documentation content"

content_hash = hashlib.sha256(content).hexdigest()
```

A hash can help detect whether the captured content has changed.

For example:

```text
Revision A:
    content_hash = abc...

Revision B:
    content_hash = def...
```

If the content changes, the hash will normally change as well.

### 7.1 Why store a content hash?

A content hash can help with:

- Detecting content changes.
- Identifying duplicate content.
- Avoiding unnecessary reprocessing.
- Associating a captured revision with a particular content fingerprint.
- Verifying that retrieved or stored content matches an expected digest.

### 7.2 A hash does not store the content

A hash is not a compressed copy of the original document.

It cannot be used to reconstruct the original content.

Therefore, ResolveIQ must store the actual captured document separately, such as in S3, and store the hash in revision metadata.

### 7.3 A hash is not encryption

Hashing and encryption are different.

- Hashing produces a digest and is generally one-way.
- Encryption transforms content so it can be recovered using the appropriate key.

A SHA-256 content hash does not protect a document's confidentiality.

### 7.4 Normalize content consistently

If the same logical document is represented with different line endings or encoding, its raw bytes may differ and produce different hashes.

If ResolveIQ wants to compare normalized text rather than exact source bytes, it must define a consistent normalization process before hashing.

The system should be explicit about whether the hash represents:

- The exact captured artifact bytes.
- Extracted text.
- Normalized text.

These are not interchangeable.

## 8. Original document storage: Amazon S3 and PostgreSQL

**Decision record reference:** D-008 — Original Document Storage — Amazon S3 vs PostgreSQL.

ResolveIQ's proposed storage separation is:

- S3 stores original captured document artifacts.
- PostgreSQL stores structured metadata, revision records, chunks, embeddings, and references to the S3 objects.

### 8.1 S3 objects and keys

Amazon S3 is object storage.

An object is stored in a bucket and identified by an object key.

For example:

```text
Bucket:
    resolveiq-k8s-docs-...

Object key:
    kubernetes/deprecation-guide/sha256-abc123.html
```

The key identifies the object within the bucket.

It is not a traditional filesystem path, even though it can contain slash-separated prefixes that look like folders.

### 8.2 S3 Versioning

When bucket versioning is enabled, S3 can preserve multiple versions of an object stored under the same key.

This is useful for recovery and historical retention.

However, versioning does not make a bucket automatically immutable. A principal with sufficient permissions may still delete objects or versions, and a new upload to the same key can create a newer current version.

### 8.3 Content-addressed object keys

A content-addressed key incorporates a content fingerprint into the key.

For example:

```text
kubernetes/deprecation-guide/sha256-abc123.html
kubernetes/deprecation-guide/sha256-def456.html
```

If the content changes and the hash changes, the new artifact receives a different key.

This reduces the chance that a new revision accidentally overwrites the old object.

Content-addressed naming and S3 Versioning solve related but different problems:

- Content-addressed keys give different content different object keys.
- S3 Versioning preserves multiple versions under the same key.
- S3 Object Lock can provide stronger retention controls when correctly configured.

The current ResolveIQ bucket has versioning enabled and Object Lock disabled. Therefore, do not describe the current bucket as strictly immutable or WORM-protected.

### 8.4 Store an object key, not the full file, in the revision row

The revision table can store an `object_key` that identifies the source artifact in S3.

For example:

```text
document_revisions.object_key
    =
kubernetes/deprecation-guide/sha256-abc123.html
```

The application can use the bucket name and object key to locate the file.

Do not store AWS credentials in the database or in document metadata.

### 8.5 S3 does not replace PostgreSQL

S3 is not responsible for relational integrity, SQL joins, or pgvector similarity search.

The chunks and embeddings remain in PostgreSQL because they are part of the retrieval system.

Moving original files to S3 does not automatically improve vector-query performance. Database performance must be evaluated using actual query plans, indexes, and workload measurements.

## 9. Normalization and avoiding unnecessary duplication

Database normalization is the process of structuring relational data to reduce undesirable redundancy and update anomalies.

For example, the source title should generally be stored in the `documents` table rather than copied into every chunk record.

The chunk can reach the source title through its revision and document relationships.

This gives us a normalized structure:

```text
documents
    id
    title

document_revisions
    id
    document_id

document_chunks
    id
    revision_id
    content
```

A JOIN can retrieve the source title when required.

Normalization does not mean that duplication is always wrong. Some systems deliberately denormalize selected data for performance or operational reasons. Such choices should be justified by measured needs.

For the initial ResolveIQ design, clear relational ownership and traceability are more important than premature denormalization.

## 10. Constraints and data integrity

A schema should enforce important rules where possible.

Examples:

- Primary keys must be unique.
- Required fields should be `NOT NULL`.
- Revision foreign keys must reference existing documents.
- Chunk foreign keys must reference existing revisions.
- A content hash should have the expected representation.
- `valid_until`, when present, should be later than `valid_from`.

A conceptual SQL constraint:

```sql
CHECK (
    valid_until IS NULL
    OR valid_until > valid_from
)
```

This assumes `valid_from` is non-null and uses the half-open interval convention.

Application-level validation is also necessary. Database constraints and Pydantic validation serve different layers:

- Pydantic validates incoming application data.
- Database constraints protect stored data, including writes made through other code paths.

Both are useful.

## 11. Why immutable revisions are important

ResolveIQ's purpose depends on historical evidence.

If a documentation source changes, replacing the previous captured revision would destroy the ability to trace old evidence.

Instead, a new revision should be captured and associated with the same logical document.

Conceptually:

```text
documents
    Kubernetes Deprecation Guide

document_revisions
    Revision A
    Revision B
    Revision C
```

Each revision retains its own captured artifact and its own chunks.

This supports historical provenance.

However, preserving multiple revisions alone does not implement bitemporal modelling.

Phase 1 stores valid-time metadata. It does not yet model transaction-time history comprehensively.

## 12. Valid time versus transaction time

These concepts are important for understanding the future roadmap.

### 12.1 Valid time

Valid time describes when a fact applies in the real world.

Example:

```text
An API became unavailable starting in Kubernetes version X.
```

The validity metadata describes when that statement applies.

### 12.2 Transaction time

Transaction time describes when the system stored or recorded a fact.

Example:

```text
ResolveIQ ingested a documentation revision on 2026-11-20.
```

That is an ingestion or recording event.

### 12.3 Why the distinction matters

A document might describe a change that became effective in the past, but ResolveIQ might only ingest that document later.

These are two different timelines:

```text
Valid time:
    When the documented behaviour applies

Transaction time:
    When ResolveIQ recorded the evidence
```

Phase 1 includes `ingested_at` as basic ingestion metadata and `valid_from` / `valid_until` for applicability.

That alone is not a complete bitemporal database.

Bitemporal modelling requires explicitly tracking both valid-time and transaction-time intervals and supporting queries that reconstruct what the system knew at a particular recorded time.

Do not claim bitemporal support merely because the schema contains `ingested_at`.

## 13. Schema design trade-offs

### 13.1 Why four tables?

The proposed design separates:

- Logical source identity.
- Captured historical revisions.
- Derived chunks.
- Incoming tickets.

This gives each table a clear responsibility and supports the key relationships.

### 13.2 Why not add diagnosis tables immediately?

We could introduce tables such as:

- `diagnoses`
- `ticket_evidence`
- `retrieval_runs`
- `evaluation_results`

These may become useful for storing diagnosis history, citation provenance, evaluation, and auditability.

However, they are not automatically required for the initial walking skeleton.

Add them when the implementation needs persistent diagnosis records or when evaluation and traceability requirements justify them.

### 13.3 Why not store a document revision's entire content in PostgreSQL?

It is technically possible, but the current architecture separates original artifacts into S3 while PostgreSQL stores the structured information needed for retrieval.

This keeps the responsibilities clearer, but introduces a cross-service consistency problem and additional AWS configuration.

### 13.4 Why not store validity only on the document?

Because different evidence sections can have different applicability periods.

Chunk-level metadata is more precise for evidence retrieval, provided the validity information is derived accurately.

## 14. Common schema-design mistakes

1. **Mixing source identity with a particular revision.**
   This makes it easier to overwrite historical content and harder to preserve provenance.

2. **Connecting chunks directly to a document when revision identity matters.**
   This loses the explicit link to the exact captured revision.

3. **Assigning validity dates without evidence.**
   This can cause historically incorrect diagnoses.

4. **Treating an unknown end date as proof of permanent validity.**
   Unknown and unlimited are not equivalent.

5. **Using strings for semantic version comparisons.**
   Lexicographic ordering can produce incorrect results.

6. **Storing only a content hash.**
   A hash cannot reconstruct the original content.

7. **Assuming S3 Versioning guarantees immutability.**
   Versioning preserves object versions but is not, by itself, a strict WORM guarantee.

8. **Assuming moving files to S3 makes vector search faster.**
   Vector retrieval still operates on database records and depends on query design and indexing.

9. **Adding tables and indexes for hypothetical future features.**
   Unnecessary complexity slows implementation and increases maintenance.

10. **Confusing valid time with transaction time.**
    Both timelines answer different questions.

## 15. Milestone 1.9 — Interview questions

### Basic

**Q1. What is database schema design?**

It is the process of defining the structure of a database, including tables, columns, data types, keys, relationships, and constraints.

**Q2. Why does ResolveIQ separate documents from document revisions?**

A document represents a logical source, while a revision represents a captured state of that source. Separating them allows historical versions to be preserved without overwriting earlier content.

**Q3. Why does a chunk reference a revision rather than only a document?**

Because a chunk is derived from a particular captured revision. The relationship preserves provenance and identifies exactly which revision produced the chunk.

**Q4. What is a content hash?**

A content hash is a fixed-length digest calculated from content using a hash function such as SHA-256. It can help detect changes and identify duplicates.

**Q5. Does a hash store or encrypt the original document?**

No. A hash is a fingerprint, not a reversible copy or encryption mechanism. The original content must be stored separately.

### Intermediate

**Q6. Why does ResolveIQ need chunk-level validity metadata?**

Different sections of the same document may describe behaviour applicable during different periods. Chunk-level validity allows retrieval to evaluate individual evidence segments rather than incorrectly assigning one validity interval to the entire source.

**Q7. Why is chunking not enough to determine validity?**

Chunking only divides content into segments. It does not establish when a statement became applicable or ceased to apply. Validity must be derived from reliable historical evidence.

**Q8. Explain the half-open validity interval.**

An interval `[valid_from, valid_until)` includes its start and excludes its end. The corresponding condition is `valid_from <= incident_at` and `incident_at < valid_until`, with a separate case for a NULL end date.

**Q9. Why should Kubernetes versions not be compared as ordinary strings?**

String comparison is lexicographic, not semantic version comparison. For example, `"1.9"` can sort after `"1.10"` as a string even though version 1.9 is older. A proper version parser/comparator is needed.

**Q10. What is the difference between valid time and transaction time?**

Valid time describes when a fact applies in the real world. Transaction time describes when the system recorded that fact.

**Q11. Does storing `ingested_at` make ResolveIQ bitemporal?**

No. It provides ingestion metadata. A bitemporal system needs explicit transaction-time history and the ability to query what the system recorded at a particular point in time, alongside valid-time history.

**Q12. What is database normalization?**

Normalization organizes relational data to reduce unnecessary duplication and update anomalies by separating entities and connecting them through keys.

### Advanced and scenario-based

**Q13. A document changes. How should ResolveIQ preserve historical evidence?**

It should retain the logical document identity, capture a new revision, store the new artifact, calculate its content fingerprint, and create new chunk records associated with that revision. Existing revision and chunk records should remain available for historical traceability.

**Q14. Why might one document need multiple validity intervals?**

Different sections may describe separate API behaviours or changes with different applicability periods. One document-level interval would be too coarse to represent all of them accurately.

**Q15. What happens if `valid_until` is inclusive in one part of the system and exclusive in another?**

Boundary errors can occur. Evidence may be treated as valid or invalid on the wrong date, leading to inconsistent retrieval. The interval convention must be defined and used consistently in ingestion, queries, and tests.

**Q16. What is the difference between S3 Versioning and content-addressed keys?**

S3 Versioning preserves multiple versions under the same object key. Content-addressed keys assign different keys to different content fingerprints. They can be used together, but solve different problems.

**Q17. Does S3 Versioning guarantee immutability?**

No. It preserves object versions, but authorised operations can still delete objects or versions. Stronger retention controls such as S3 Object Lock are separate capabilities.

**Q18. What if S3 upload succeeds but the PostgreSQL insert fails?**

An unreferenced object may remain in S3. The application needs a retry, reconciliation, or cleanup strategy. PostgreSQL and S3 do not share one ordinary ACID transaction.

**Q19. Why is the S3 object key stored in PostgreSQL?**

The database needs a reference to locate the original artifact associated with a revision. Storing the key preserves that reference without storing the full file in the relational row.

**Q20. Why is the ticket table initially independent of document chunks?**

Tickets are incoming incidents, while chunks are reusable documentation evidence. Retrieval connects them during processing. A persistent ticket-to-evidence relationship can be introduced later if the application needs to store diagnosis history or audit trails.

**Q21. How would you prevent an invalid validity interval from entering the database?**

Use application validation and database constraints. For example, reject an interval where `valid_until` is not later than `valid_from`. The database constraint protects stored data even if a write bypasses the API validation layer.

**Q22. How would you represent a source whose historical validity dates cannot be established?**

Do not invent dates. Preserve the source and its provenance, represent uncertainty explicitly according to the data model, and ensure retrieval does not treat unknown applicability as verified historical evidence.

**Q23. Why is preserving revisions not equivalent to bitemporal modelling?**

Revision preservation records multiple captured source states. Bitemporal modelling additionally tracks when facts were valid and when the system believed or recorded them, enabling historical as-of queries over both timelines.

**Q24. How does this schema support citation traceability?**

A chunk can be traced through its `revision_id` to a revision record, then through `document_id` to the logical source. The revision can also reference the original S3 artifact. This provides a provenance path from retrieved evidence to the captured source.

## 16. What is and is not implemented after these milestones

### Concepts covered

- Relational database fundamentals.
- Primary and foreign keys.
- One-to-many relationships.
- SQL basics and JOINs.
- PostgreSQL and pgvector responsibilities.
- Embeddings and vector similarity.
- SQLAlchemy ORM and Session concepts.
- Transactions and ACID.
- Database indexes and query plans.
- Proposed four-table schema.
- Document revision lineage.
- Chunk-level validity.
- Content hashes.
- S3 object storage and cross-service consistency.
- Valid time versus transaction time.

### Proposed, not yet implemented

- PostgreSQL schema and tables.
- SQLAlchemy ORM models.
- Database connection and session lifecycle in the application.
- pgvector extension and vector column.
- Alembic migrations.
- S3 application upload/download module.
- Revision capture and content-hash workflow.
- Chunk ingestion and embedding storage.
- Temporal and version-aware retrieval queries.

### Important implementation boundary

The schema described here is a design proposal. The actual implementation may require adjustments after we inspect the selected database environment, pgvector compatibility, SQLAlchemy mappings, and the concrete ingestion and retrieval requirements.

Any changes should be explained and recorded as decisions rather than silently changing the architecture.


# ResolveIQ — Additional Technical Foundations

# Section A — Kubernetes Foundations for ResolveIQ

**Purpose:** Understand the platform whose API documentation ResolveIQ ingests and uses for incident diagnosis.

**Required depth:** Application developer and Kubernetes API consumer. This is not a Kubernetes cluster-administration curriculum.

## A1. What is Kubernetes?

Kubernetes is an open-source platform for automating the deployment, scaling, and management of containerized applications.

A container packages an application and its dependencies into an isolated execution environment. Kubernetes manages these containers across a cluster of machines.

Kubernetes helps manage concerns such as:

- Running application instances.
- Restarting failed workloads.
- Scaling the number of application instances.
- Providing network access to workloads.
- Managing configuration and secrets.
- Performing rolling updates.
- Maintaining the desired state of applications.

For ResolveIQ, Kubernetes is primarily the domain whose APIs, resources, versions, and deprecation history we need to understand.

**Important distinction:** Kubernetes is not itself a cloud provider. It can run on cloud infrastructure, on-premises machines, or local development environments.

## A2. What is a Kubernetes cluster?

A Kubernetes cluster is a collection of machines managed by Kubernetes.

A cluster has two broad parts:

1. Control plane — manages the cluster.
2. Worker nodes — run application workloads.

A simplified architecture:

```text
                 Kubernetes Cluster
                         |
             +-----------+-----------+
             |                       |
        Control Plane            Worker Nodes
             |                       |
       +-----+------+           +----+-----+
       | API Server |           |  Node 1  |
       |   etcd     |           |   Pods   |
       | Scheduler  |           +----------+
       | Controllers|           |  Node 2  |
       +------------+           |   Pods   |
                                +----------+
```

### A2.1 Control plane

The control plane makes decisions about the cluster and observes its state.

Important components:

**kube-apiserver**

- Exposes the Kubernetes HTTP API.
- Receives API requests from clients and cluster components.
- Validates and processes API operations.
- Acts as the central communication point for the control plane.

This component is particularly important for ResolveIQ because Kubernetes resources are managed through this API.

**etcd**

- A distributed key-value store.
- Stores Kubernetes cluster state and configuration data.
- The API server uses it as the backing store for Kubernetes objects.

You do not need to administer etcd for ResolveIQ, but you should understand that Kubernetes API objects are persisted as cluster state.

**kube-scheduler**

- Watches for Pods that have not yet been assigned to a node.
- Selects an appropriate node based on scheduling requirements and available resources.

**kube-controller-manager**

- Runs controller processes.
- Controllers observe the current state and attempt to move it toward the desired state.

### A2.2 Worker nodes

Worker nodes are the machines that run application workloads.

Important components:

**kubelet**

- Runs on each node.
- Communicates with the control plane.
- Ensures that the containers described by assigned Pods are running.

**Container runtime**

- Runs containers.
- Kubernetes commonly uses a container runtime such as containerd or CRI-O.

**kube-proxy**

- Implements network-related behaviour for Services on nodes, where the cluster uses kube-proxy.
- Not every Kubernetes networking implementation uses kube-proxy in the same way; some use alternative implementations.

### A2.3 Why this architecture matters

Suppose a user reports:

> My application is not starting after a Kubernetes upgrade.

This symptom does not immediately prove that a Kubernetes API was removed.

Possible causes include:

- Invalid or unsupported API version.
- Invalid manifest fields.
- Image-pull failures.
- Scheduling problems.
- Container startup failures.
- Resource constraints.
- Configuration problems.
- Networking issues.

ResolveIQ must use the actual ticket evidence and documentation rather than equating every application failure with API deprecation.

## A3. Containers, Pods, and workloads

These terms are related but are not interchangeable.

### A3.1 Container

A container is an isolated running process environment packaged with its required dependencies.

Kubernetes does not normally manage an individual application container directly as its primary workload unit. It manages Pods.

### A3.2 Pod

A Pod is the smallest deployable unit in Kubernetes.

A Pod can contain one or more containers that share certain resources, including network identity and, when configured, storage volumes.

A Pod is not the same thing as a container.

Example:

```text
Pod: web-app
    |
    +-- Container: application
    |
    +-- Container: sidecar (optional)
```

A Pod is generally ephemeral. If it fails or is replaced, the replacement may be a different Pod with a different identity.

### A3.3 Deployment

A Deployment manages a replicated application workload through ReplicaSets and Pods.

For example, a Deployment can declare that three replicas of an application should be running.

The Deployment controller works toward making the actual state match the desired state.

A simplified manifest:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web-app
spec:
  replicas: 3
  selector:
    matchLabels:
      app: web-app
  template:
    metadata:
      labels:
        app: web-app
    spec:
      containers:
        - name: web-app
          image: nginx:latest
```

This example is illustrative. A production manifest should use a deliberate image version and include appropriate probes, resource requests/limits, security settings, and other configuration.

### A3.4 Other workload resources

Know the purpose of these common resources:

| Resource | Purpose |
|---|---|
| Pod | Runs one or more containers |
| Deployment | Manages replicated, usually stateless workloads |
| ReplicaSet | Maintains a specified number of Pod replicas |
| StatefulSet | Manages workloads requiring stable identities or storage associations |
| DaemonSet | Runs a Pod on selected nodes, commonly one per eligible node |
| Job | Runs a task that completes |
| CronJob | Creates Jobs on a schedule |

ResolveIQ does not need to administer all these resources. It should recognize their names and understand their general purpose because tickets and documentation may refer to them.

## A4. Kubernetes objects and the declarative model

Kubernetes objects are persistent entities representing the desired state of the cluster.

A Kubernetes object is often described as a record of intent.

For example:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: payments-api
  namespace: production
spec:
  replicas: 3
  selector:
    matchLabels:
      app: payments-api
  template:
    metadata:
      labels:
        app: payments-api
    spec:
      containers:
        - name: payments-api
          image: example/payments-api:v1
```

Important fields:

**apiVersion**

Identifies the API group and version used to represent the object.

**kind**

Identifies the kind of object, such as Deployment, Pod, or Service.

**metadata**

Contains identifying and descriptive information such as name, namespace, labels, annotations, and other metadata.

**spec**

Describes the desired state requested by the user.

**status**

Describes the observed state reported by Kubernetes components.

### A4.1 Desired state versus actual state

Suppose a Deployment specifies:

```yaml
spec:
  replicas: 3
```

The desired state is three replicas.

If only two Pods are currently running, Kubernetes controllers observe the difference and attempt to correct it.

This is the reconciliation model:

```text
Desired State
      |
      v
Controller observes actual state
      |
      v
Compare desired and actual state
      |
      v
Take corrective action
      |
      v
Repeat
```

This continuous reconciliation is a fundamental Kubernetes concept.

## A5. Kubernetes API fundamentals

The Kubernetes API is a resource-oriented HTTP API.

Clients such as `kubectl`, controllers, and external applications communicate with the API server.

The API supports operations such as:

- GET — retrieve resources.
- POST — create resources or invoke certain operations.
- PUT — replace resources.
- PATCH — partially update resources.
- DELETE — delete resources.

The exact supported operations and subresources depend on the resource.

### A5.1 API groups

Kubernetes APIs are organized into API groups.

An API group organizes related resources.

Examples:

- `apps`
- `batch`
- `networking.k8s.io`
- `rbac.authorization.k8s.io`

There is also the legacy core API group, which is represented by an empty group name in API paths and manifests.

### A5.2 API versions

API groups can expose multiple versions.

Common stability tracks include:

| Version pattern | Stability level |
|---|---|
| v1alpha1 | Alpha |
| v1beta1 | Beta |
| v1 | Generally Available (GA) |

These labels communicate the maturity and stability expectations of the API.

A stable `v1` API is not the same thing as Kubernetes cluster version `v1.30`.

The first refers to an API version. The second refers to the Kubernetes software release.

### A5.3 API group/version versus cluster version

This distinction is critical for ResolveIQ.

Consider:

```text
Cluster version:       v1.29.0
API group/version:     networking.k8s.io/v1
Resource:              Ingress
```

These fields answer different questions:

- Cluster version: Which Kubernetes release is running?
- API group/version: Which version of the API is being requested?
- Resource: Which kind of API resource is involved?

A cluster release can expose multiple API groups and versions simultaneously.

The cluster version alone does not identify the API version used in a failing request.

### A5.4 API group/version/resource path

A Kubernetes API path commonly has the following form:

```text
/apis/<group>/<version>/<resource>
```

For example:

```text
/apis/networking.k8s.io/v1/ingresses
```

The core API group uses a different path form:

```text
/api/v1/pods
```

A resource is the API endpoint collection, while a kind is the object schema/type represented by that resource. They are closely related but are not identical terms.

### A5.5 API deprecation and removal

Deprecation means that an API is discouraged and may be removed in a future release, according to its applicable policy.

Removal means that the API is no longer served by the relevant Kubernetes release.

These are different states.

A deprecated API can continue working for some releases. A removed API can cause requests to fail because the endpoint is no longer served.

Kubernetes has a formal API deprecation policy. The policy depends on the API's stability level and release history.

For example, the policy distinguishes GA, beta, and alpha APIs. Do not memorize a simplified rule without checking the policy applicable to the API and Kubernetes release.

Starting in Kubernetes 1.19, requests to deprecated REST API endpoints can produce a Warning response header. Kubernetes also records deprecation-related audit information and exposes a metric indicating deprecated API requests.

This can provide evidence that an API is deprecated, but it does not by itself establish that the API has already been removed.

### A5.6 Why ResolveIQ needs historical API evidence

Suppose a ticket reports:

```text
Cluster version: 1.24
Incident date: 2022-10-15
API: policy/v1beta1
Resource: PodDisruptionBudget
```

ResolveIQ must determine:

1. Was the API available in the reported Kubernetes release?
2. Was it deprecated at that time?
3. Had it already been removed?
4. Was a replacement API available?
5. Which migration guidance applied at the incident date?

A current documentation page may describe later behaviour. It cannot automatically be treated as evidence for an older incident.

This is why the project stores historical revisions and validity metadata.

## A6. `kubectl`

`kubectl` is the primary command-line tool for communicating with a Kubernetes cluster.

It sends requests to the Kubernetes API server.

Common commands:

```bash
kubectl version
kubectl get nodes
kubectl get pods
kubectl get deployments
kubectl get services
kubectl describe pod <pod-name>
kubectl logs <pod-name>
kubectl get events
```

These commands are useful for inspecting cluster state and debugging workloads.

For ResolveIQ, understanding what these commands reveal is useful because support tickets may include their output.

### A6.1 kubeconfig and context

`kubectl` needs to know which cluster and identity to use.

A kubeconfig file can contain:

- Cluster connection information.
- User authentication information.
- Contexts combining a cluster, user, and optionally a namespace.

A context helps select the target cluster and identity.

A command such as:

```bash
kubectl config current-context
```

shows the active context.

Be careful with commands that modify resources. ResolveIQ is a diagnosis engine, not a tool that should automatically modify production clusters.

## A7. Namespaces

A namespace provides a way to isolate groups of namespaced Kubernetes resources within a cluster.

Examples:

- `default`
- `kube-system`
- `production`
- `staging`

Two Deployments can have the same name if they are in different namespaces.

Not all Kubernetes resources are namespaced. Nodes and PersistentVolumes are examples of cluster-scoped resources.

For ResolveIQ, a namespace can be useful ticket context, but it is not a Kubernetes cluster version or an API version.

## A8. Services and networking basics

A Pod's IP address is not a stable application endpoint. Pods can be replaced.

A Service provides a stable way to expose a logical set of Pods over the cluster network.

Common Service types include:

- ClusterIP
- NodePort
- LoadBalancer
- ExternalName

A Service commonly selects Pods using labels and selectors.

For ResolveIQ, recognize these resources and their purpose. Deep cluster networking, CNI implementation, routing, ingress controllers, service meshes, and network policy administration are outside the initial project scope.

## A9. Kubernetes versioning and compatibility

Kubernetes versions are commonly expressed as:

```text
major.minor.patch
```

Example:

```text
1.29.3
```

The components mean:

- Major version.
- Minor release.
- Patch release.

Kubernetes also defines a version skew policy describing supported version differences between components such as the API server, kubelet, and other control-plane components.

This matters because a cluster is not always a collection of components running exactly the same version.

ResolveIQ's Phase 1 ticket schema records the cluster version. The application will need a deliberate version-parsing and comparison strategy before using versions in retrieval filters.

Do not compare versions as ordinary strings.

## A10. What Kubernetes knowledge is expected for ResolveIQ?

You should be able to explain:

1. What Kubernetes is and what a cluster contains.
2. Control plane versus worker nodes.
3. API server, etcd, scheduler, and controllers at a high level.
4. Container versus Pod.
5. Deployment, Service, Namespace, and other common resources.
6. Kubernetes objects, manifests, `apiVersion`, `kind`, `metadata`, `spec`, and `status`.
7. API groups, versions, resources, and endpoints.
8. Cluster version versus API group/version.
9. Deprecation versus removal.
10. How `kubectl` communicates with the API server.
11. Why incident date and cluster version are both needed for historical diagnosis.
12. Why a failing workload does not automatically prove an API deprecation issue.

You do not need to claim expertise in:

- Operating production clusters.
- Kubernetes cluster installation and upgrades.
- Advanced networking and CNI internals.
- Helm chart authoring.
- Service mesh administration.
- Cloud infrastructure provisioning.
- Kubernetes security administration.
- EKS, AKS, or GKE operations.

Those are separate skill areas.

## A11. Kubernetes interview questions

**Q1. What is Kubernetes?**

An open-source platform for automating deployment, scaling, and management of containerized applications.

**Q2. What is a Kubernetes cluster?**

A cluster consists of a control plane and worker nodes. The control plane manages the cluster, while worker nodes run application workloads.

**Q3. What is the role of the API server?**

It exposes the Kubernetes HTTP API and acts as the central interface through which users, components, and external clients communicate with the cluster.

**Q4. What is etcd?**

A distributed key-value store used by Kubernetes to persist cluster state.

**Q5. What is a Pod?**

The smallest deployable unit in Kubernetes. It contains one or more containers that share certain resources.

**Q6. What is the difference between a Pod and a Deployment?**

A Pod runs containers. A Deployment manages a replicated application workload, using ReplicaSets and Pods to maintain the desired number of replicas and support updates.

**Q7. What is a Kubernetes object?**

A persistent API resource representing cluster state or desired configuration, such as a Pod, Deployment, or Service.

**Q8. What is the difference between `spec` and `status`?**

`spec` represents the desired state, while `status` represents the observed state reported by Kubernetes.

**Q9. What is an API group?**

A logical grouping of related Kubernetes API resources.

**Q10. What is the difference between Kubernetes cluster version and API group/version?**

Cluster version identifies the Kubernetes software release. API group/version identifies the version of a particular API being used.

**Q11. What is the difference between API deprecation and removal?**

Deprecation announces that an API is discouraged and may be removed under the relevant policy. Removal means the release no longer serves that API endpoint.

**Q12. Why does ResolveIQ need both cluster version and incident date?**

Cluster version helps determine which APIs and behaviours are supported by the cluster. Incident date helps determine which historical documentation evidence was applicable at that time.

**Q13. Does every Kubernetes resource belong to a namespace?**

No. Some resources are namespaced, while others are cluster-scoped.

**Q14. How does kubectl communicate with Kubernetes?**

It uses the Kubernetes API, typically authenticating and selecting a cluster through kubeconfig or in-cluster configuration.

**Q15. A Deployment fails after an upgrade. Does that prove an API was removed?**

No. It could be caused by scheduling, image-pull, configuration, resource, networking, or API compatibility problems. The evidence must be examined before attributing the incident to API removal.

## A12. Official Kubernetes references

- Cluster architecture: https://kubernetes.io/docs/concepts/architecture/
- Kubernetes API: https://kubernetes.io/docs/concepts/overview/kubernetes-api/
- Kubernetes objects: https://kubernetes.io/docs/concepts/overview/working-with-objects/
- kubectl: https://kubernetes.io/docs/concepts/overview/kubectl/
- Namespaces: https://kubernetes.io/docs/concepts/overview/working-with-objects/namespaces/
- API deprecation policy: https://kubernetes.io/docs/reference/using-api/deprecation-policy/
- Deprecation guide: https://kubernetes.io/docs/reference/using-api/deprecation-guide/
- Version skew policy: https://kubernetes.io/releases/version-skew-policy/

---

# Section B — AWS and Amazon S3 Foundations for ResolveIQ

**Purpose:** Understand the AWS account, IAM, S3, security configuration, credentials, and Python SDK integration used by ResolveIQ.

**Required depth:** Understand and safely implement a small application integration with S3. This is not a full AWS cloud-engineering curriculum.

## B1. What is AWS?

Amazon Web Services (AWS) is a cloud computing platform offering services for compute, storage, databases, networking, security, analytics, and other infrastructure needs.

Instead of buying and maintaining all infrastructure yourself, you can use AWS services over the internet.

Examples:

| AWS service | General purpose |
|---|---|
| Amazon S3 | Object storage |
| Amazon EC2 | Virtual machines |
| AWS Lambda | Serverless functions |
| Amazon RDS | Managed relational databases |
| Amazon VPC | Virtual networking |
| AWS IAM | Identity and access management |
| Amazon CloudWatch | Monitoring and observability |

ResolveIQ currently uses only a small part of AWS: Amazon S3 for original document artifacts and IAM for access control.

Do not infer that using S3 means ResolveIQ is an AWS-hosted application. The application can run locally or on another hosting platform and communicate with S3 through its API.

## B2. AWS account, root user, IAM identity, and region

These terms are different.

### B2.1 AWS account

An AWS account is the top-level account boundary that owns AWS resources and billing.

The S3 bucket created for ResolveIQ belongs to the AWS account.

### B2.2 Root user

The root user is the identity associated with the email address used to create the AWS account.

It has extensive privileges across the account.

It should not be used for ordinary application access or everyday development operations.

Protect it with MFA and do not create root access keys for application code.

### B2.3 IAM

AWS Identity and Access Management (IAM) controls who or what can access AWS resources and which operations they can perform.

IAM concepts include:

- Users.
- Groups.
- Roles.
- Policies.
- Permissions.
- Access keys.
- Temporary credentials.

### B2.4 Region

An AWS Region is a geographic area in which AWS operates infrastructure.

For ResolveIQ, the bucket was created in:

```text
ap-southeast-2
```

This is the AWS Asia Pacific (Sydney) Region.

The region matters because an application must communicate with the correct regional service endpoint.

A bucket name and region are configuration values, not credentials.

### B2.5 AWS account versus AWS Builder ID

An AWS Builder ID is a separate identity used for certain AWS developer experiences.

It is not the same thing as an AWS account and does not replace IAM or the AWS account root user.

Do not confuse account sign-in identities with the identities used by application code to access S3.

## B3. IAM: Identity and Access Management

IAM determines which identities can perform which actions on which AWS resources.

This is central to application security.

### B3.1 IAM user

An IAM user is an identity within an AWS account.

Depending on its configuration, it can have console credentials, programmatic access keys, or both.

ResolveIQ created an IAM user:

```text
resolveiq-local-dev
```

This user was created for local development access to the S3 bucket.

It is not the AWS root user.

### B3.2 IAM role

An IAM role is an identity with a set of permissions that can be assumed by an authorised principal.

Roles are commonly used for workloads running on AWS infrastructure.

For example, an application running on EC2 or an AWS container service can receive temporary credentials through an attached role rather than storing long-lived access keys in its environment.

For a deployed ResolveIQ application, an IAM role or another supported temporary-credential mechanism is generally preferable to permanent access keys when the hosting platform supports it.

### B3.3 IAM policy

A policy is a document that defines permissions.

IAM policies are written in JSON.

A policy statement commonly contains:

- `Effect`: Allow or Deny.
- `Action`: Which operations are permitted or denied.
- `Resource`: Which resources the statement applies to.
- `Condition`: Optional conditions restricting when the statement applies.
- `Principal`: Used in resource-based policies to identify who the policy applies to.

Not every policy type contains every field.

### B3.4 Least privilege

Least privilege means granting an identity only the permissions it needs to perform its task.

For example, an application that only needs to upload and download objects from one bucket should not receive unrestricted access to every AWS service and resource.

This reduces the damage that can occur if credentials are exposed or the application is compromised.

### B3.5 IAM policy structure

The ResolveIQ custom policy contains two statements:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ListResolveIQBucket",
      "Effect": "Allow",
      "Action": [
        "s3:ListBucket"
      ],
      "Resource": "arn:aws:s3:::resolveiq-k8s-docs-814404478251-ap-southeast-2-an"
    },
    {
      "Sid": "ReadWriteResolveIQObjects",
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:PutObject"
      ],
      "Resource": "arn:aws:s3:::resolveiq-k8s-docs-814404478251-ap-southeast-2-an/*"
    }
  ]
}
```

Understand each field:

**Version**

Identifies the policy language version. `2012-10-17` is the standard policy language version commonly used in IAM policies. It is not the date the policy was created.

**Statement**

Contains one or more permission statements.

**Sid**

An optional statement identifier used to make a statement easier to identify.

**Effect**

`Allow` grants the specified permission, subject to the full AWS authorization evaluation.

**Action**

Identifies the API operations allowed by the statement.

**Resource**

Identifies the AWS resource to which the permission applies.

### B3.6 Why are there two different resource ARNs?

The first statement uses:

```text
arn:aws:s3:::bucket-name
```

This identifies the bucket itself.

The second statement uses:

```text
arn:aws:s3:::bucket-name/*
```

This identifies objects within the bucket.

This distinction matters because bucket-level operations and object-level operations use different resource ARNs.

For example:

- `s3:ListBucket` is a bucket-level permission.
- `s3:GetObject` is an object-level permission.
- `s3:PutObject` is an object-level permission.

Adding an object-level permission does not automatically grant bucket-level listing permission.

### B3.7 What permissions were deliberately excluded?

The ResolveIQ policy does not grant:

- `s3:DeleteObject`
- `s3:*`
- `s3:PutBucketPolicy`
- Unrestricted access to other buckets.

This is an intentional least-privilege design.

However, `s3:PutObject` can still create a new object or write to an existing key. The absence of `DeleteObject` does not make the bucket immutable.

S3 Versioning and content-addressed keys provide additional protection for historical content, but they are not equivalent to a strict write-once retention policy.

### B3.8 Identity-based versus resource-based policies

An identity-based policy is attached to an IAM identity, such as a user or role.

A resource-based policy is attached to a resource, such as an S3 bucket policy.

ResolveIQ currently uses a customer-managed identity-based policy attached to its IAM development user.

The bucket does not need a public bucket policy for this application to access it.

AWS authorization can involve multiple policy types and explicit denies. Do not assume that one Allow statement guarantees access in every situation.

## B4. Access keys and AWS credentials

AWS SDKs need credentials to authenticate programmatic requests.

An IAM user's access key consists of:

- Access Key ID.
- Secret Access Key.

Temporary credentials can additionally include a session token.

The access key ID identifies the credential pair. The secret access key is used as part of request authentication and must remain confidential.

An access key is not the same as the AWS account password.

### B4.1 Why credentials must not be hardcoded

Never put credentials directly into source code:

```python
# Do not do this
s3 = boto3.client(
    "s3",
    aws_access_key_id="ACTUAL_ACCESS_KEY",
    aws_secret_access_key="ACTUAL_SECRET_KEY",
)
```

This creates a risk that credentials will be exposed through:

- Git commits.
- Screenshots.
- Logs.
- Shared code.
- Error reports.
- Public repositories.

Use an appropriate credential provider mechanism instead.

### B4.2 Environment variables

Boto3 can load credentials from environment variables, including:

```text
AWS_ACCESS_KEY_ID
AWS_SECRET_ACCESS_KEY
AWS_SESSION_TOKEN
```

The AWS region can be configured separately, for example:

```text
AWS_DEFAULT_REGION=ap-southeast-2
```

The session token is generally relevant when using temporary credentials.

### B4.3 `.env` and python-dotenv

A `.env` file is a local development convention for storing environment configuration.

It is not an AWS service and does not itself secure secrets.

ResolveIQ uses `python-dotenv` to load values from the local `.env` file into the process environment.

Conceptually:

```python
from dotenv import load_dotenv

load_dotenv()
```

After loading, libraries that read environment variables can access those values.

Important distinction:

- `.env` is a local file.
- Environment variables are values available to the running process.
- Boto3 is the AWS SDK that reads credentials and communicates with AWS.

The `.env` file must be excluded from Git.

ResolveIQ's `.gitignore` excludes `.env` and `.env.*`.

A public `.env.example` can contain placeholder values, but must never contain real credentials.

### B4.4 Boto3 credential provider chain

Boto3 searches several supported locations for credentials and uses the first applicable source it finds.

These can include:

- Explicit credentials passed to a client or Session.
- Environment variables.
- Assume-role providers.
- IAM Identity Center.
- Shared AWS credentials files.
- Container credential providers.
- Instance metadata credentials associated with an IAM role.

The exact lookup order is documented by Boto3 and can evolve.

This is important when debugging unexpected credentials. The application might use credentials from an environment variable or AWS profile rather than the credentials you expected.

Do not pass secret credentials directly in application source code merely to control which provider Boto3 uses.

### B4.5 Long-lived versus temporary credentials

Long-lived access keys remain valid until deactivated, deleted, or otherwise invalidated.

Temporary credentials expire and are normally refreshed through the identity provider or role-assumption mechanism.

AWS recommends temporary credentials and IAM roles for workloads where supported.

For local development, an IAM user's access key can be used, but it must be restricted, protected, and rotated or deactivated when necessary.

For deployment, prefer the hosting platform's supported IAM role or temporary credential integration rather than copying a developer's access key into production configuration.

### B4.6 Credential exposure response

If an access key is exposed:

1. Treat it as compromised.
2. Deactivate or revoke it promptly.
3. Check relevant access activity.
4. Investigate whether it was used.
5. Create replacement credentials only if needed.
6. Update the application configuration securely.

Removing a key from a later Git commit does not guarantee that the credential is safe. It may remain in Git history, forks, caches, or logs.

## B5. Amazon S3: Object storage

Amazon Simple Storage Service (S3) is an object storage service.

It stores data as objects inside buckets.

S3 is designed for storing and retrieving objects, such as:

- Documents.
- Images.
- Backups.
- Logs.
- Data exports.
- Static assets.

ResolveIQ uses S3 for original captured documentation artifacts.

### B5.1 Bucket

A bucket is a container for objects.

ResolveIQ's bucket:

```text
resolveiq-k8s-docs-814404478251-ap-southeast-2-an
```

The bucket belongs to the user's AWS account and is located in `ap-southeast-2`.

A bucket has configuration such as:

- Region.
- Versioning.
- Public access settings.
- Encryption defaults.
- Policies.
- Lifecycle configuration.

### B5.2 Object

An object is the stored data plus associated metadata.

An S3 object consists conceptually of:

- Object data.
- Object key.
- System metadata.
- Optional user-defined metadata.
- A version ID when versioning is enabled.

For ResolveIQ, the object data is the captured original documentation artifact.

### B5.3 Object key

An object key uniquely identifies an object within a bucket.

Example:

```text
kubernetes/deprecation-guide/sha256-abc123.html
```

The combination of bucket and key identifies the current object. When versioning is enabled, the version ID can identify a particular historical object version.

S3 is not a conventional filesystem. The slash-separated key is a naming convention that the console displays like folders.

### B5.4 Prefixes

A prefix is the beginning portion of an object key.

For example:

```text
kubernetes/deprecation-guide/
```

This prefix can group related objects.

A possible ResolveIQ key layout:

```text
kubernetes/
    deprecation-guide/
        sha256-abc123.html
        sha256-def456.html
    deprecation-policy/
        sha256-123abc.html
```

These are object key prefixes, not necessarily physical directories.

### B5.5 Bucket name, key, and version ID

These are different identifiers:

| Identifier | Meaning |
|---|---|
| Bucket name | Identifies the bucket |
| Object key | Identifies an object within that bucket |
| Version ID | Identifies a particular version of an object when versioning is enabled |

The database should store the object key and, when exact S3 version retrieval is required, the S3 version ID as well.

A key alone identifies the current object version, not necessarily the exact historical version.

## B6. S3 Versioning, content-addressed keys, and immutability

These concepts must not be confused.

### B6.1 S3 Versioning

S3 Versioning allows multiple versions of an object to be retained under the same object key.

Example:

```text
Key: kubernetes/deprecation-guide/current.html

Version A
Version B
Version C
```

Uploading a new object to the same key creates a new version when versioning is enabled.

This helps recover earlier versions and preserve historical data.

### B6.2 Content-addressed keys

A content-addressed key includes a hash of the content.

Example:

```text
kubernetes/deprecation-guide/sha256-abc123.html
kubernetes/deprecation-guide/sha256-def456.html
```

Different content produces a different hash and therefore a different key.

This helps avoid accidentally writing new content over an earlier artifact.

The hash must be computed from a clearly defined representation of the source, such as exact artifact bytes or normalized extracted text.

### B6.3 Object Lock

S3 Object Lock provides retention controls designed to prevent objects from being deleted or overwritten for a specified retention period or indefinitely under a configured legal hold.

It is a separate feature with configuration and operational implications.

ResolveIQ's current bucket has Object Lock disabled.

Therefore, the project must not claim strict WORM storage or Object Lock protection.

### B6.4 How these features work together

| Feature | What it provides |
|---|---|
| S3 Versioning | Preserves multiple versions under the same key |
| Content-addressed keys | Different content receives different keys |
| Object Lock | Retention controls that can prevent deletion or overwrite during the protected period |

For ResolveIQ's current MVP, versioning plus content-addressed keys is a reasonable approach. Object Lock is not required for the initial implementation.

## B7. S3 security configuration

The current ResolveIQ bucket was created with the following configuration.

| Setting | Current configuration | Purpose |
|---|---|---|
| Bucket type | General purpose | Standard S3 object storage bucket |
| Region | `ap-southeast-2` | Sydney |
| Object ownership | Bucket owner enforced | ACLs disabled; bucket owner owns objects |
| Block Public Access | All enabled | Prevents public access paths |
| Versioning | Enabled | Preserves object versions |
| Default encryption | SSE-S3 | Server-side encryption using S3-managed keys |
| Object Lock | Disabled | No Object Lock retention configuration |

### B7.1 Block Public Access

S3 Block Public Access provides controls to prevent public access to buckets and objects.

ResolveIQ stores source artifacts for application use, not public website hosting.

Keeping public access blocked is appropriate.

The application accesses objects through authenticated AWS requests using IAM permissions.

A private bucket does not mean the application cannot access it. It means access must be authorised.

### B7.2 Object Ownership and ACLs

S3 supports access-control lists (ACLs), but modern bucket configurations can use Bucket owner enforced object ownership, which disables ACLs.

ResolveIQ uses Bucket owner enforced.

This simplifies ownership and access management by relying on IAM and bucket policies rather than object ACLs.

### B7.3 Server-side encryption

Server-side encryption means S3 encrypts object data at rest.

ResolveIQ uses SSE-S3, where S3 manages the encryption keys.

SSE-S3 is the standard default encryption configuration for new S3 objects.

Encryption at rest does not replace access control. A principal still needs appropriate permissions to retrieve an object.

### B7.4 Shared responsibility

AWS operates and secures the underlying cloud infrastructure, but the customer remains responsible for configuring access, protecting credentials, managing data, and using services securely.

For ResolveIQ, this includes:

- Protecting IAM credentials.
- Keeping the bucket private.
- Restricting IAM permissions.
- Preventing secrets from entering Git.
- Managing stored document data.
- Reviewing cost and retention.
- Handling application-level access and errors.

Using AWS does not automatically make the application secure.

## B8. S3 operations and permissions

Common S3 operations include:

| Operation | Typical IAM action |
|---|---|
| List objects in a bucket | `s3:ListBucket` |
| Read an object | `s3:GetObject` |
| Upload/write an object | `s3:PutObject` |
| Delete an object | `s3:DeleteObject` |

The exact permissions needed can depend on the API operation and configuration.

For example, multipart uploads and certain encryption or tagging configurations may require additional permissions.

ResolveIQ's current policy includes:

- `s3:ListBucket`
- `s3:GetObject`
- `s3:PutObject`

It intentionally excludes delete permission.

The connection test has only verified listing permission so far. Upload and download permissions still need to be tested.

## B9. Boto3: AWS SDK for Python

Boto3 is the AWS SDK for Python.

An SDK provides a programming-language interface for interacting with a service's API.

Instead of manually constructing and signing HTTP requests to S3, Python code can use Boto3.

ResolveIQ installed Boto3 as a project dependency.

### B9.1 Client

A Boto3 client provides a low-level interface to AWS service operations.

Example:

```python
import boto3

s3_client = boto3.client(
    "s3",
    region_name="ap-southeast-2",
)
```

The client exposes operations corresponding closely to AWS service APIs.

Examples:

```python
s3_client.list_objects_v2(...)
s3_client.put_object(...)
s3_client.get_object(...)
s3_client.head_object(...)
```

For a service integration where explicit operations and request parameters matter, a client is a suitable choice.

### B9.2 Resource

Boto3 also provides a higher-level resource interface for supported services.

Example:

```python
import boto3

s3_resource = boto3.resource(
    "s3",
    region_name="ap-southeast-2",
)

bucket = s3_resource.Bucket("example-bucket")
```

A resource exposes object-oriented abstractions.

The client and resource interfaces are not identical. Not every service feature is available through a resource abstraction.

For ResolveIQ, using the S3 client is a straightforward choice because we need explicit upload, download, listing, and metadata operations.

### B9.3 Client versus resource

| Client | Resource |
|---|---|
| Lower-level service interface | Higher-level object-oriented interface |
| Operations closely resemble AWS API operations | Exposes service resources as Python objects |
| Explicit request/response structures | Often provides more convenient abstractions |
| Suitable for precise service operations | Useful for supported object-oriented workflows |

Do not assume that using a resource makes the underlying AWS operation more reliable or secure.

## B10. Boto3 connection and authentication flow

When the application creates an S3 client and performs an operation, the broad flow is:

```text
ResolveIQ Python application
        |
        v
Boto3 client
        |
        v
Credential provider chain
        |
        v
AWS request authentication and signing
        |
        v
S3 regional endpoint
        |
        v
IAM authorization evaluation
        |
        v
S3 operation
        |
        v
Response or error
```

Important distinctions:

- Boto3 is the SDK.
- Credentials establish the identity making the request.
- IAM policies determine which operations that identity is allowed to perform.
- The region determines the regional service endpoint.
- S3 performs the requested operation if the request is authenticated and authorised.

A successful authentication does not guarantee that every S3 operation is permitted.

## B11. Uploading and downloading objects

A typical ResolveIQ ingestion operation will eventually:

1. Capture or obtain a source document.
2. Determine its content representation.
3. Calculate a content hash.
4. Construct an object key.
5. Upload the artifact to S3.
6. Store the bucket, key, and relevant version metadata in PostgreSQL.

### B11.1 Upload using a file path

A common Boto3 method is:

```python
s3_client.upload_file(
    Filename="local-document.html",
    Bucket=bucket_name,
    Key=object_key,
)
```

This uploads a local file to S3.

### B11.2 Uploading bytes

If content is already in memory, the client can use `put_object`:

```python
s3_client.put_object(
    Bucket=bucket_name,
    Key=object_key,
    Body=document_bytes,
    ContentType="text/html",
)
```

The `Body` contains the object data.

The `ContentType` describes the media type. It is metadata, not a guarantee that the content is valid HTML.

### B11.3 Downloading an object

A client can retrieve an object:

```python
response = s3_client.get_object(
    Bucket=bucket_name,
    Key=object_key,
)

document_bytes = response["Body"].read()
```

The returned response contains metadata and a streaming body.

For large objects, avoid reading everything into memory without considering size. Stream or use file-download methods where appropriate.

### B11.4 Exact historical object version

If the application needs a particular S3 version, it should use the version ID:

```python
response = s3_client.get_object(
    Bucket=bucket_name,
    Key=object_key,
    VersionId=version_id,
)
```

This is important because a key without a version ID generally retrieves the current version.

For ResolveIQ, preserving the exact source artifact associated with a database revision is useful for provenance and reproducibility.

## B12. S3 and PostgreSQL consistency

S3 and PostgreSQL are separate services.

A normal PostgreSQL transaction cannot atomically commit an S3 upload and a database insert together.

Consider this workflow:

```text
1. Upload original document to S3.
2. Insert revision metadata into PostgreSQL.
3. Insert chunk records into PostgreSQL.
4. Commit database transaction.
```

Possible failure:

- S3 upload succeeds.
- PostgreSQL insert fails.
- The S3 object exists without a database reference.

Another possible failure:

- PostgreSQL metadata is inserted.
- S3 upload fails.
- The database references an object that does not exist.

This is a cross-service consistency problem.

### B12.1 Practical handling

For the MVP, we can use a simple, explicit workflow:

1. Calculate a deterministic content hash.
2. Construct a content-addressed object key.
3. Upload the artifact.
4. Verify the upload succeeded.
5. Insert revision metadata and chunk records in a PostgreSQL transaction.
6. If the database transaction fails, retain enough information to retry or identify the unreferenced object.
7. Add reconciliation or cleanup logic when needed.

This is not a distributed transaction. It is an application-level strategy for handling partial failure.

### B12.2 Idempotency

An operation is idempotent if repeating it produces the same intended result rather than creating unintended duplicates or side effects.

For example, if the same document content is ingested twice and the object key is derived from its content hash, both attempts can target the same key.

The database ingestion workflow must also prevent duplicate revision or chunk records where appropriate.

Content-addressed keys help with storage idempotency, but do not automatically make the entire ingestion pipeline idempotent.

## B13. Error handling and retries

AWS operations can fail for different reasons.

Examples:

| Error category | Possible meaning |
|---|---|
| Authentication failure | Credentials are missing, invalid, expired, or unusable |
| Access denied | Identity lacks permission or another policy blocks access |
| NoSuchBucket | Bucket name is incorrect or bucket is unavailable |
| NoSuchKey | Requested object key does not exist |
| Network error | Request could not reach the service or response was interrupted |
| Throttling or transient service error | Request may succeed if retried appropriately |

Boto3 commonly exposes AWS service errors through `ClientError` and lower-level failures through botocore exceptions.

A robust application should:

- Catch expected exceptions.
- Preserve useful error context.
- Avoid logging secret credentials.
- Retry only appropriate transient failures.
- Use bounded retries and backoff.
- Avoid blindly retrying permanent errors such as invalid permissions.
- Ensure retries do not create duplicate database state.

Do not catch every exception and silently continue. That can make a failed upload look successful.

## B14. AWS cost and account limitations

Cloud services are not automatically free.

Costs can arise from:

- Storage volume.
- Number of requests.
- Data transfer.
- Retrieval operations.
- Additional features or services.

ResolveIQ must remain within the user's zero-budget constraint.

The current AWS account was created under a Free plan with promotional credits and a stated time limit. This is not a guarantee of permanent free usage.

The current account's displayed plan and restrictions must be checked before enabling additional features or upgrading.

The bucket is in Sydney because that is the region assigned to the current account configuration. Do not upgrade or enable paid account features merely to change the region without reviewing the consequences.

For the MVP:

- Keep the existing bucket.
- Avoid adding unnecessary AWS services.
- Monitor the account's usage and credits.
- Avoid large test uploads.
- Do not enable paid features without explicit approval.
- Plan a migration or export before the current Free plan expires.

## B15. ResolveIQ's actual AWS setup and verified status

This section records what has actually been configured, not what the application is already capable of doing.

### B15.1 Created resources

- AWS account using the Free plan.
- S3 general-purpose bucket:
  `resolveiq-k8s-docs-814404478251-ap-southeast-2-an`
- Region: `ap-southeast-2`.
- Bucket Versioning enabled.
- Block Public Access enabled.
- Bucket owner enforced; ACLs disabled.
- SSE-S3 encryption.
- Object Lock disabled.
- IAM customer-managed policy: `ResolveIQS3DocumentAccess`.
- IAM development user: `resolveiq-local-dev`.
- Restricted policy attached to the development user.
- Local `.env` file configured.
- `.env` and `.env.*` excluded through `.gitignore`.
- `boto3` installed.
- `python-dotenv` installed.

### B15.2 Actual IAM permissions

The custom policy allows:

- Listing the ResolveIQ bucket.
- Reading objects.
- Writing objects.

It does not grant delete permission or unrestricted S3 access.

### B15.3 Actual connection test

A temporary script used Boto3 and `python-dotenv` to:

1. Load `.env`.
2. Read the configured region.
3. Create an S3 client.
4. Call `list_objects_v2`.
5. Print the returned object count.

Actual output:

```text
AWS authentication successful.
Bucket: resolveiq-k8s-docs-814404478251-ap-southeast-2-an
Region: ap-southeast-2
Objects currently in bucket: 0
```

This verifies:

- The local process loaded credentials successfully.
- Boto3 authenticated successfully.
- The bucket was reachable in the configured region.
- The IAM identity could list the bucket.
- The bucket was empty at the time of the test.

It does NOT verify:

- Upload permission.
- Download permission.
- Object version retrieval.
- Content-addressed storage.
- Application-level S3 integration.
- PostgreSQL/S3 consistency.
- Production credential management.

These must be tested during implementation.

## B16. AWS interview questions

### Basic

**Q1. What is AWS?**

A cloud computing platform providing services for storage, compute, networking, databases, security, and other infrastructure needs.

**Q2. What is Amazon S3?**

An object storage service that stores objects inside buckets.

**Q3. What is a bucket?**

A container for S3 objects. A bucket has configuration such as region, versioning, access controls, and encryption settings.

**Q4. What is an S3 object key?**

The unique name identifying an object within a bucket.

**Q5. What is IAM?**

AWS Identity and Access Management, which controls identities and their permissions to access AWS resources.

**Q6. What is the difference between an IAM user and an IAM role?**

An IAM user is an identity that can have long-term credentials. A role is an assumable identity that typically provides temporary credentials to an authorised principal.

**Q7. What is an IAM policy?**

A JSON document defining permissions, such as which actions are allowed or denied on which resources.

**Q8. What is least privilege?**

Granting only the permissions necessary for an identity to perform its intended tasks.

**Q9. What is Boto3?**

The AWS SDK for Python. It allows Python applications to interact with AWS services.

**Q10. What is the difference between an AWS access key and a secret access key?**

The access key ID identifies the credential pair. The secret access key is confidential authentication material used to sign requests.

### Intermediate

**Q11. Why does ResolveIQ use S3 for original documents?**

S3 is designed for object storage. It separates original document artifacts from PostgreSQL's structured metadata, chunks, and embeddings.

**Q12. Why does the application need IAM permissions even when the bucket is private?**

A private bucket is accessible only through authorised access. IAM credentials identify the requester, and policies determine which operations are permitted.

**Q13. Why does the policy use separate bucket and object ARNs?**

Bucket-level operations such as listing apply to the bucket ARN. Object operations such as reading and writing apply to object ARNs.

**Q14. What is the difference between S3 Versioning and content-addressed keys?**

Versioning preserves multiple versions under the same key. Content-addressed keys assign different keys to different content fingerprints.

**Q15. Does S3 Versioning make a bucket immutable?**

No. Versioning preserves object versions, but does not by itself prevent authorised deletion or modification operations.

**Q16. What is SSE-S3?**

Server-side encryption using S3-managed encryption keys. It encrypts object data at rest.

**Q17. What does Block Public Access do?**

It provides controls to prevent public access to S3 buckets and objects.

**Q18. Why should credentials not be hardcoded?**

Hardcoded credentials can leak through source control, logs, screenshots, and shared code. Use a supported credential provider mechanism instead.

**Q19. What is the purpose of `python-dotenv`?**

It loads values from a local `.env` file into the process environment. It is a convenience for configuration, not an AWS authentication service.

**Q20. What is the difference between a Boto3 client and resource?**

A client exposes a lower-level service API interface. A resource provides a higher-level object-oriented abstraction for supported services.

### Advanced and scenario-based

**Q21. Authentication succeeds, but `PutObject` returns AccessDenied. Why?**

Authentication only establishes the requester's identity. Authorization is a separate evaluation. The IAM policy may not permit `s3:PutObject`, or another policy, permission boundary, service control, or resource policy may deny the request.

**Q22. Why can `ListBucket` work while `GetObject` fails?**

They are different operations and use different resource scopes. The identity may have permission to list the bucket but not read the requested object.

**Q23. What happens if a new upload uses the same key when versioning is enabled?**

S3 creates a new object version under that key. The earlier version is retained unless later removed under the applicable permissions and retention configuration.

**Q24. Why use content-addressed keys if versioning is already enabled?**

Content-addressed keys give different content different names and reduce accidental overwrites. Versioning provides an additional history mechanism for objects stored under the same key.

**Q25. What happens if the S3 upload succeeds but the PostgreSQL transaction fails?**

An unreferenced object can remain in S3. The application needs a retry, reconciliation, or cleanup strategy.

**Q26. Why is an IAM role preferable for a deployed workload?**

A supported IAM role can provide temporary credentials without embedding a developer's long-lived access key in deployment configuration.

**Q27. Why is a successful S3 list operation not enough to declare the integration complete?**

It verifies only the tested authentication, region, bucket access, and listing permission. Upload, download, version retrieval, error handling, and application-level integration still require separate tests.

**Q28. How would you handle a transient S3 failure?**

Use bounded retries with backoff for appropriate transient failures, preserve error context, and make operations idempotent where possible. Do not retry permanent authorization or configuration errors blindly.

**Q29. Why can't PostgreSQL and S3 share a normal ACID transaction?**

They are separate services with independent transaction mechanisms. A PostgreSQL transaction cannot atomically commit an S3 operation. The application must handle partial failures explicitly.

**Q30. What is the difference between encryption and access control?**

Encryption protects data confidentiality in storage or transit. Access control determines who is allowed to perform operations. Encryption does not replace IAM permissions.

## B17. Official AWS and Boto3 references

- AWS IAM best practices: https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html
- Root user best practices: https://docs.aws.amazon.com/IAM/latest/UserGuide/root-user-best-practices.html
- S3 User Guide: https://docs.aws.amazon.com/AmazonS3/latest/userguide/
- S3 Versioning: https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html
- S3 Block Public Access: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html
- S3 encryption: https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryption.html
- Boto3 credentials: https://docs.aws.amazon.com/boto3/latest/guide/credentials.html
- Boto3 configuration: https://docs.aws.amazon.com/boto3/latest/guide/configuration.html
- Boto3 quickstart: https://docs.aws.amazon.com/boto3/latest/guide/quickstart.html

**Documentation rule:**

- Concepts will progress from Learned to Understood to Implemented only when supported by demonstrated knowledge or actual implementation evidence.

