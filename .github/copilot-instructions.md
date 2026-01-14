# Copilot / AI Agent Instructions

**Purpose:** Short, actionable guidance so an AI agent can be productive immediately in this repository.

## Big picture
- Small learning repo with three small programs:
  - `main.py` — Python CLI Blackjack game (single-file, interactive).
  - `projects/app.py` — Minimal Flask app with a login form (`projects/templates/login.html`).
  - `main.java` — Java ATM example (contains compilation/runtime bugs; intended as an exercise).

## How to run (examples) ⚙️
- Python scripts (assumes Python 3.8+):
  - Blackjack: `python main.py`
  - Flask app: install Flask (`pip install flask`) then either:
    - `python projects/app.py` (file contains `app.run(debug=True)`), or
    - `FLASK_APP=projects.app flask run` (if you prefer `flask run`).
- Java (example workflow): fix compilation errors in `main.java`, then `javac main.java` and `java ATM`.

## Important files and patterns 🔎
- `main.py` — uses simple functions and `input()` for interaction; prefer preserving f-strings and CLI UX when modifying.
- `projects/` — Flask app, uses `templates/login.html` and expects static files under Flask's `static` dir (template references `/static/style.css`).
- `main.java` — contains many deliberate syntax/name errors; when editing, follow standard Java conventions (correct imports, `public static void main(String[] args)`, `Scanner`, `System`, semicolons, method names like `nextInt()` / `nextDouble()`).

## Concrete guidance for AI edits ✅
- Do not introduce real credentials; `projects/app.py` currently uses hard-coded test credentials (`USER="admin"`, `PASS="1234"`) — if altering behavior, prefer adding an environment-based override (example: set `ATM_PIN` to override the Java ATM PIN) and document it in the PR.
- If fixing `main.java`, prefer minimal, well-commented atomic commits that make the file compile and run; example fixes include:
  - Replace `input.java.io;` → `import java.util.Scanner;`
  - Fix the signature `public static void main(String[] args)` and types (`String`, `Scanner`) and add missing semicolons.
  - Fix `Scanner input = new Scanner(System.in);` and use `input.nextInt()` / `input.nextDouble()` correctly.
- For the Flask app, keep routes and template names stable; update `templates/login.html` if you change form fields or routes.

## Tests & CI
- There are no tests or CI configured. If adding tests, include a short README note and a `requirements-dev.txt` or `pyproject` entry so reviewers can run them locally.

## PR & commit hints 📝
- Keep commits small, focused and include one-line imperative summary: e.g., `fix(java): compile main.java` or `feat(flask): add env-config for login creds`.
- Add a short PR description explaining runtime verification steps (how you ran `python main.py` or `python projects/app.py`).

---

If any of this is incomplete or you'd like agent behavior tightened to stricter rules (e.g., ban editing `main.java` at all), say which files to lock down or expand and I'll iterate. Thanks!