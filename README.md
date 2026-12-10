# GitHub User Activity CLI

[**GitHub User Activity**](https://roadmap.sh/projects/github-user-activity) is a lightweight command-line interface (CLI) built with Python and [Rich](https://github.com/rich-dev/rich) to display GitHub user activity directly from the terminal. It fetches activity events from the GitHub API and presents them in a clean, formatted way.

---

## ✨ Features

- **Fetch GitHub User Activity** → Display recent events (pushes, issues, pulls, etc.) for any GitHub user
- **Customizable Message Formatting** → Reusable message templates per event type with placeholders like `{repo}` and `{count}`
- **Rich Terminal Formatting** → Colorful and formatted output using the Rich library
- **CLI Entry Point** → `github-user-activity` command for easy usage

---

## ⚡ Installation

### Option 1: Install globally with `uv` (Recommended)

You can install `github-user-activity` as a global CLI tool directly from GitHub:

```bash
uv tool install git+https://github.com/6GinT0/Github-User-Activity.git
```

*(Alternatively, using `pip`: `pip install git+https://github.com/6GinT0/Github-User-Activity.git`)*

### Option 2: Local development

1. Clone the repository:
   ```bash
   git clone https://github.com/6GinT0/Github-User-Activity.git
   cd Github-User-Activity
   ```

2. Sync dependencies with `uv`:
   ```bash
   uv sync
   ```

---

## 🚀 Usage

If installed globally, run `github-user-activity` directly (or prefix with `uv run` during local development):

```bash
$ github-user-activity [username]

$ github-user-activity --help
```

### Examples

```bash
$ github-user-activity kamranahmedse
```

---

## 🛠️ Development

This project uses `ruff` for linting and formatting:

```bash
uv run ruff check .
uv run ruff format .
```

---

## 📜 License

This project is licensed under the **MIT License**.
You are free to use, modify, and distribute it.