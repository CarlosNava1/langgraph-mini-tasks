# Mini Task Manager with LangGraph

A small Python project that uses a LangGraph workflow to add, list, and complete tasks from the terminal. It needs no API keys or external services.

## Requirements

- Python 3.10 or later

## Installation

Create and activate a virtual environment:

```bash
python -m venv .venv

# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install LangGraph:

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Use the menu to add a task, view the list, or mark a task as complete. Tasks are stored in memory and reset when the program exits.

## How it works

The graph receives an action and the current state. A node validates and applies the action, then returns the updated state and a terminal message:

```text
START → manage_task → END
```

## Publish to GitHub

Create an empty repository named `langgraph-mini-tasks` under `CarlosNava1`, then run these commands from this folder:

```bash
git init
git add .
git commit -m "Add LangGraph mini task manager"
git branch -M main
git remote add origin https://github.com/CarlosNava1/langgraph-mini-tasks.git
git push -u origin main
```
