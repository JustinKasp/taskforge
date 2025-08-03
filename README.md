# TaskForge

**TaskForge** is a terminal-based task manager with tagging, filtering, and stateful storage in JSON. It features a rich CLI interface for adding, listing, and completing tasks.

## Features

- Add tasks with title, description, and tags
- List by tag or completion state
- Mark tasks as complete
- Persistent local JSON storage
- Rich TUI with `rich` formatting

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Add a task:

```bash
python main.py add "Write blog post" --desc "Explain GPT token limits" --tags writing,ai
```

List all tasks:

```bash
python main.py list
```

Filter by tag:

```bash
python main.py list --tag ai
```

Complete a task:

```bash
python main.py complete 1
```
