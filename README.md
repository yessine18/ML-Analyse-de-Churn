# Churn Modeling With CRISP

This repository contains a small Flask web app for a churn modeling project using the CRISP-DM process. The CSV dataset is included and the app serves a simple interface for interacting with the model/data.

Project layout
- `Churn Modeling With CRISP` - (possibly a folder with notebooks or notes)
- `Churn_Modelling.csv` - dataset used for modeling
- `app ML/` - Flask application
  - `app ML/app.py` - Flask app entrypoint
  - `app ML/static/` - static assets (CSS)
    - `css/style.css`
  - `app ML/templates/` - HTML templates
    - `index.html`

What this README contains
- Quick start (Windows PowerShell)
- Dependencies and recommended Python version
- How to run the Flask app
- Common troubleshooting
- Next steps and suggestions

Requirements / assumptions
- Python 3.8+ (3.10 or 3.11 recommended)
- The repository root is the folder containing `Churn_Modelling.csv` and the `app ML/` folder
- The Flask app in `app ML/app.py` is the server and expects to be run from the project root (or with working directory set to `app ML/`)

Quick start (PowerShell)

1) Open PowerShell and change to the project directory:

```powershell
cd "c:\Users\USER\Downloads\Fakhfakh.yessine-20251017T093847Z-1-001\Fakhfakh.yessine"
```

2) (Optional but recommended) Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation because of the execution policy, enable it for the session:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.\.venv\Scripts\Activate.ps1
```

3) Install dependencies

This project likely needs Flask and common data libraries. Create a minimal `requirements.txt` if one does not exist, then install:

```powershell
pip install flask pandas scikit-learn matplotlib seaborn
# Optional: freeze to requirements.txt
pip freeze > requirements.txt
```

4) Run the Flask app

From the project root run (two options):

- Run directly with python, telling it the path to `app ML/app.py`:

```powershell
python "app ML/app.py"
```

- Or change to the app directory and run:

```powershell
cd "app ML"
python app.py
```

By default Flask may bind to http://127.0.0.1:5000. Open that address in your browser.

Troubleshooting
- If you see an ImportError, ensure you're using the virtual environment and that dependencies are installed.
- If `app ML/app.py` expects a specific current working directory, run it from the `app ML` folder.
- If port 5000 is in use, set the environment variable or change the port in `app.py`.

Recommended next steps
- Add a `requirements.txt` tracking exact dependencies.
- Add a small run script or `Makefile` / `tasks.json` for convenient local runs.
- Add unit tests for any model preprocessing and a simple integration test for Flask endpoints.
- Document the expected Flask configuration (DEBUG, SECRET_KEY, env vars) in a `.env` file and add a `.env.example`.

License & Attribution
- No license file is included. Add an appropriate `LICENSE` file if you plan to share this project.

Contact
- For help, open an issue in the project or contact the maintainer.
