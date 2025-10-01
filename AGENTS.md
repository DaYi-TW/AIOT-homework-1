# Repository Guidelines

## Project Structure & Module Organization
The repository is intentionally flat. `streamlit_app.py` hosts the Streamlit UI and should contain all interactive controls. `app.py` serves as the baseline CRISP-DM script that regenerates `linear_regression_model.pkl`. Documentation sits alongside code (`README.md`, `architecture.md`, `log.md`, `GEMINI.md`). Store any new notebooks or exploratory assets in a dedicated `notebooks/` or `experiments/` folder and keep dataset snapshots under `data/` so they stay versionable.

## Build, Test, and Development Commands
- `python -m venv .venv && .venv\Scripts\activate` isolates dependencies on Windows shells.
- `pip install -r requirements.txt` installs Streamlit, scikit-learn, NumPy, pandas, and Matplotlib.
- `streamlit run streamlit_app.py` launches the interactive dashboard; use the sidebar controls to validate new features.
- `python app.py` reruns the offline regression pipeline and refreshes the serialized model.

## Coding Style & Naming Conventions
Follow Python 3.10+ idioms with 4-space indentation and descriptive `snake_case` identifiers. Keep Streamlit widgets grouped by functional sections, mirroring the comment headers already in `streamlit_app.py`. Prefer f-strings for formatting and document non-obvious logic with single-line comments. When adding modules, include module-level docstrings that summarize intent and key inputs.

## Testing Guidelines
Automated tests are not yet present; add them under `tests/` with filenames matching `test_*.py`. Use `pytest` and `pytest-mock` if mocking is required, and add any new tooling to a dedicated `requirements-dev.txt`. For UI changes, pair code changes with a screenshot or GIF captured from `streamlit run ...`. Re-run `python app.py` after major refactors to ensure the saved model still serializes cleanly.

## Commit & Pull Request Guidelines
Commits follow short, imperative messages (`Add README.md`, `Initial commit`); continue that style and keep the first line under 72 characters. Push logically grouped changes, including regenerated artifacts when they influence runtime behaviour. Every PR should describe the problem, the approach, manual validation steps, and link to any tracking issue. Attach UI evidence for visual tweaks and call out any migrations or dependency changes for reviewers.
