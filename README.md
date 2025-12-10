# Phase 1 Console Todo Application

This is Phase 1 of the Evolution of Todo hackathon - a console-based Todo application built with Python 3.13+ using Test-Driven Development (TDD) approach.

## Features

- Create new tasks with title and optional description
- View all tasks with completion status
- Mark tasks as complete/incomplete
- Update task titles
- Delete tasks
- 100% test coverage with TDD approach

## Setup

### Prerequisites

- Python 3.13+
- UV package manager

### Installation

```bash
# Clone and setup
git clone https://github.com/MustafaAgentBuilder/Hackathon-II.git
cd Hackathon-II
git checkout 001-phase1-console

# Install dependencies
uv sync --dev

# Run tests
uv run pytest
```

## Usage

```bash
# Add a task
python src/main.py add-task "Buy groceries" "Get milk, eggs, bread"

# List all tasks
python src/main.py list-tasks

# Complete a task
python src/main.py complete-task 1

# Update a task
python src/main.py update-task 1 "Buy groceries and household items"

# Delete a task
python src/main.py delete-task 1
```

## Development

This project follows the Evolution of Todo Constitution with:
- Test-First Development (TDD)
- Spec-Driven Architecture
- AI-Native Development (Claude Code)
- Evolutionary Progression

## Architecture

- `src/models/`: Data entities (Task, TaskList)
- `src/services/`: Business logic and CLI services
- `src/cli/`: Command-line interface
- `src/lib/`: Shared utilities and exceptions
- `tests/`: Unit and integration tests

## License

MIT License