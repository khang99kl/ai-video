# Contributing to Infisical

Thank you for considering contributing to **Infisical**! This guide explains how to set up your development environment, verify your changes, and submit pull requests for review by the repository maintainer, **@khang99kl**.

---

## 1. Maintainer & Repository Overview

- **Repository:** [khang99kl/infisical](https://github.com/khang99kl/infisical)
- **Repository Description:** Infisical — adapted from a trending project
- **Primary Language:** Python
- **Default Branch:** `main`
- **Homepage / Live URL:** https://khang99kl.github.io/infisical/
- **Owner GitHub Profile:** https://github.com/khang99kl
- **License:** MIT License (Copyright 2026 @khang99kl)
- **Topics:** ai, cli, infisical, open-source, python

Infisical is an open-source platform for secrets, certificates, and identity management. Secrets are stored encrypted and injected at runtime, never in code.

---

## 2. Prerequisites & Local Development Setup

### Runtime & Package Manager

- **Runtime:** Python 3
- **Package Manager:** `pip` (via `requirements.txt`)

### Installation Steps

1. **Fork the repository** on GitHub to your own account.
2. **Clone your fork** locally:

   ```bash
   git clone https://github.com/<your-username>/infisical.git
   cd infisical
   ```

3. **Create a virtual environment** (recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

4. **Install dependencies** from `requirements.txt`:

   ```bash
   pip install -r requirements.txt
   ```

5. **Environment Variables**

   Copy `.env.example` to `.env` if present, and fill in any required values.  
   *(Note: This repository does not currently ship a `.env.example` file. If one is added later, reference it here.)*

   Example:

   ```bash
   cp .env.example .env
   # Edit .env with your local configuration values
   ```

6. **Run the package** to verify installation:

   ```bash
   python -m infisical
   ```

---

## 3. Exact Verification Commands Before Submitting a PR

Before opening a pull request, run the following checks to ensure your changes are valid.

### Run the Application

```bash
python -m infisical
```

### Install / Reinstall Dependencies

```bash
pip install -r requirements.txt
```

### Python Syntax Check (all project files)

```bash
python -m py_compile infisical/__init__.py infisical/__main__.py infisical/_impl.py
```

### Linting

This repository does not currently configure a dedicated linter (e.g., `flake8`, `ruff`, or `black`) in `requirements.txt` or via CI scripts. If you install one locally, run it against the `infisical/` package:

```bash
# Example if you choose to install ruff locally:
pip install ruff
ruff check infisical/
ruff format --check infisical/
```

### Existing Test Files

There are no dedicated test files (e.g., `tests/`, `test_*.py`, or `*_test.py`) currently tracked in this repository. If you add tests, place them in a `tests/` directory at the repository root and run them with:

```bash
python -m pytest tests/   # if pytest is added to requirements.txt
```

or

```bash
python -m unittest discover -s tests   # if using unittest
```

---

## 4. Branch Naming, Commit & Pull Request Process

### Branch Naming

Create a descriptive branch from `main` before making changes:

```bash
git checkout -b <branch-name> main
```

Suggested prefixes:

- `feature/` — new functionality
- `fix/` — bug fixes
- `docs/` — documentation changes
- `refactor/` — code refactoring without behavior change
- `chore/` — maintenance tasks

Example:

```bash
git checkout -b feature/add-secret-encryption main
```

### Commit Guidelines

- Write clear, imperative-subject commit messages (e.g., "Add X", "Fix Y", "Update Z").
- Keep commits atomic and focused on a single change.
- Reference related issues when applicable.

Example:

```bash
git add infisical/_impl.py
git commit -m "Add XOR-based encryption helper to _impl.py"
```

### Pull Request Process

1. **Push your branch** to your fork:

   ```bash
   git push origin <branch-name>
   ```

2. **Open a Pull Request** against `khang99kl/infisical` targeting the `main` branch.
3. **Include a clear description** of:
   - What changed and why.
   - How to verify the change.
   - Any related issue numbers.
4. **Maintainer Review:** @khang99kl will review your PR, may request changes, and will merge it once approved.
5. **Keep your branch up to date** with `main` if the maintainer requests updates:

   ```bash
   git fetch upstream
   git rebase upstream/main
   git push origin <branch-name> --force-with-lease
   ```

---

## 5. Security Vulnerability Reporting & Code of Conduct

### Security Vulnerability Reporting

If you discover a security vulnerability in Infisical, **do not open a public issue**. Instead, contact the maintainer directly:

- **Owner:** @khang99kl
- **Profile:** https://github.com/khang99kl
- **Telegram:** https://t.me/DHSpojia

Include as much detail as possible (affected versions, steps to reproduce, impact, and suggested fix if available).

### Code of Conduct

By participating in this project, you agree to:

- Be respectful and inclusive to all contributors.
- Accept constructive feedback gracefully.
- Focus on what is best for the project and its users.
- Follow the maintainer's review process and decisions.

Harassment, spam, or abusive behavior will not be tolerated.

---

## Repository Structure Reference

```
infisical/
├── __init__.py      # Package initializer
├── __main__.py      # Module entry point (`python -m infisical`)
└── _impl.py         # Core implementation (key, xor, load, main)
LICENSE              # MIT License (2026 @khang99kl)
README.md            # Project overview and badges
requirements.txt     # Python dependencies
```

---

Thank you for helping improve Infisical! 🚀
