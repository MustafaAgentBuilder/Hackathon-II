# Quick Start: Phase 1 Console Todo Application

**Purpose**: Quick setup and usage guide for Phase 1 console Todo app
**Target**: Developers implementing Phase 1 of Evolution of Todo hackathon

## Prerequisites

### Required Tools
- **Python 3.13+**: Latest Python version with UV package manager
- **UV Package Manager**: Modern Python package management
- **Git**: Version control for branch management
- **Claude Code**: AI implementation engine (constitution requirement)

### Development Environment
- **Windows**: WSL 2 recommended (as per hackathon requirements)
- **Linux/macOS**: Native support
- **Terminal**: Unicode support for checkmark characters (☐, ☑)

## Installation

### 1. Setup Environment
```bash
# Clone repository and switch to Phase 1 branch
git clone <repository-url>
cd <repository-directory>
git checkout 001-phase1-console

# Install UV if not already installed
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. Install Dependencies
```bash
# Install Python dependencies with UV
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv install pytest pytest-cov
```

### 3. Verify Setup
```bash
# Run tests to ensure environment is ready
uv run pytest --version
python --version
```

## Usage Guide

### Starting the Application
```bash
# Run the console application
python src/main.py
```

### Available Commands

#### Add New Task
```bash
# Add task with title only
python src/main.py add-task "Buy groceries"

# Add task with title and description
python src/main.py add-task "Call mom" "Discuss holiday plans"

# Add task with quoted title
python src/main.py add-task "Review project proposal"
```

#### List All Tasks
```bash
# Display all tasks with status
python src/main.py list-tasks

# Example output:
# ☐ 1. Buy groceries
# ☐ 2. Call mom - Discuss holiday plans
# ☑ 3. Review project proposal
```

#### Complete Task
```bash
# Mark task as complete
python src/main.py complete-task 1

# Output: Task #1 marked complete: Buy groceries
```

#### Update Task
```bash
# Update task title
python src/main.py update-task 2 "Call mom about holidays"

# Output: Task #2 updated: Call mom about holidays
```

#### Delete Task
```bash
# Delete task
python src/main.py delete-task 3

# Output: Task #3 deleted: Review project proposal
```

### Error Handling Examples

```bash
# Invalid task ID
python src/main.py complete-task 99
# Output: Task #99 not found

# Empty task title
python src/main.py add-task ""
# Output: Error: Task title cannot be empty
```

## Development Workflow

### Test-Driven Development (TDD)
1. **Red Phase**: Write failing tests from specification
2. **Green Phase**: Implement minimal code to pass tests
3. **Refactor Phase**: Optimize code while maintaining tests

```bash
# Run all tests
uv run pytest

# Run tests with coverage
uv run pytest --cov=src --cov-report=html

# Run specific test file
uv run pytest tests/unit/test_task.py
```

### Implementation Order
Following specification priorities:
1. **P1 Stories**: Create, List, Complete tasks
2. **P2 Stories**: Update, Delete tasks
3. **Edge Cases**: Error handling and validation

### Code Quality Standards
- **100% Test Coverage**: Required by constitution
- **Type Hints**: All functions and methods
- **PEP 8 Compliance**: Python style guidelines
- **Documentation**: Docstrings for all public methods

## Project Structure

```
src/
├── main.py              # Application entry point
├── models/
│   ├── task.py          # Task entity
│   └── task_list.py     # Task collection
├── services/
│   ├── command_parser.py    # CLI command parsing
│   ├── task_service.py      # Task operations
│   └── display_service.py   # Output formatting
├── cli/
│   ├── commands.py          # Command implementations
│   └── interface.py         # CLI interface
└── lib/
    └── exceptions.py        # Custom exceptions

tests/
├── unit/                 # Unit tests for each component
├── integration/          # End-to-end workflow tests
└── fixtures/            # Test data and helpers
```

## Performance Expectations

### Response Time Targets (from specification)
- **Task Creation**: <3 seconds total
- **List Display**: <100ms for 1000 tasks
- **Operations**: <50ms for complete/update/delete
- **Error Handling**: Immediate response

### Memory Usage
- **Per Task**: ~1KB including metadata
- **Phase I Target**: 1000+ tasks comfortably
- **Scaling**: Linear memory usage

## Troubleshooting

### Common Issues

#### Unicode Display Problems
```bash
# Ensure terminal supports unicode
# Windows: Use Windows Terminal or WSL
# macOS/Linux: Modern terminals support unicode by default
```

#### Python Version Issues
```bash
# Check Python version
python --version  # Should be 3.13+

# Install UV if missing
curl -LsSf https://astral.sh/uv/install.sh | sh
```

#### Test Failures
```bash
# Clear pytest cache
uv run pytest --cache-clear

# Run specific failing test
uv run pytest tests/path/to/test.py -v
```

### Getting Help

1. **Specification**: Reference `specs/001-phase1-console/spec.md`
2. **Implementation Plan**: Reference `specs/001-phase1-console/plan.md`
3. **Data Model**: Reference `specs/001-phase1-console/data-model.md`
4. **Constitution**: Reference `.specify/memory/constitution.md`

## Next Steps

After completing Phase 1:
1. **Review**: Verify all specification requirements met
2. **Test**: Ensure 100% test coverage
3. **Document**: Update README with project-specific details
4. **Prepare**: Code and tests ready for Phase II web transformation

Phase 1 establishes the foundation for all subsequent phases in the Evolution of Todo hackathon.