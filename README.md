# ChatMath Prototype

A locally hosted prototype for ChatMath, an LLM-based conversational mathematical visualization system developed for Junior High School math teachers at Ligao National High School (LNHS), Ligao City, Albay.

---

## Project Structure

```
manimations/
├── media/
│   ├── images/
│   ├── Tex/
│   ├── texts/
│   └── videos/
│       ├── cylinder/
│       ├── equation/
│       └── pythagorean/
├── outputs/
├── cylinder.py
├── equation.py
├── pythagorean.py
├── index.html
├── login.html
├── script.js
├── styles.css
├── serve.py
├── pyproject.toml
├── uv.lock
└── .python-version
```

### Key Files

- **index.html** — main interface of the ChatMath prototype
- **login.html** — login page for teacher authentication
- **script.js** — handles frontend logic and interactions
- **styles.css** — stylesheet for the prototype UI
- **serve.py** — local static file server for running the prototype
- **cylinder.py / equation.py / pythagorean.py** — Manim animation scripts for sample mathematical visualizations
- **media/videos/** — contains pre-rendered Manim animation outputs organized by topic

---

## Requirements

This prototype requires a preconfigured local environment. It will not run correctly without the dependencies and packages already installed during development. Environment configuration is managed via `pyproject.toml` and the `.venv` virtual environment.

> **Note:** This prototype is intended to be run on the developer's machine. Attempting to run it on a fresh machine without the pre-installed environment will likely result in errors.

---

## Running the Prototype

1. Ensure the virtual environment is activated.
2. Run `serve.py` to start the local server.
3. Open a browser and navigate to the local address provided by the server.
4. Use the assigned credentials to log in through the login page.

---

## Notes

- The prototype is designed to be viewed in **Google Chrome** only.
- Pre-rendered animations are stored in `media/videos/` and are served statically.
- This is a research prototype developed as part of a thesis project and is not intended for production deployment.
