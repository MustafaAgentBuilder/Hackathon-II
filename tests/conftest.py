"""Pytest configuration and fixtures for Phase 1 Console Todo Application"""

import pytest
import tempfile
import os
from pathlib import Path
from datetime import datetime
import sys

# Add src directory to Python path for imports
src_path = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(src_path))

# Import application modules (will be created during implementation)
try:
    from src.models.task import Task
    from src.models.task_list import TaskList
    from src.lib.exceptions import TodoError, TaskNotFoundError, ValidationError
except ImportError:
    # Models will be created during implementation
    pass


@pytest.fixture
def temp_task_list():
    """Create a temporary TaskList for testing."""
    try:
        from src.models.task_list import TaskList
        return TaskList()
    except ImportError:
        pytest.skip("TaskList not available for testing")


@pytest.fixture
def sample_task():
    """Create a sample Task for testing."""
    try:
        from src.models.task import Task
        return Task(
            id=1,
            title="Sample Task",
            description="Sample task description",
            completed=False
        )
    except ImportError:
        pytest.skip("Task not available for testing")


@pytest.fixture
def completed_task():
    """Create a completed Task for testing."""
    try:
        from src.models.task import Task
        return Task(
            id=1,
            title="Completed Task",
            description="This task is completed",
            completed=True
        )
    except ImportError:
        pytest.skip("Task not available for testing")


@pytest.fixture
def multiple_tasks():
    """Create multiple tasks for testing."""
    try:
        from src.models.task import Task
        return [
            Task(id=1, title="Task 1", description="First task"),
            Task(id=2, title="Task 2", description="Second task"),
            Task(id=3, title="Task 3", description="Third task", completed=True)
        ]
    except ImportError:
        pytest.skip("Task not available for testing")


@pytest.fixture
def empty_task_list():
    """Create an empty TaskList for testing edge cases."""
    try:
        from src.models.task_list import TaskList
        task_list = TaskList()
        # Clear any tasks that might have been created during initialization
        task_list.clear_all()
        return task_list
    except ImportError:
        pytest.skip("TaskList not available for testing")


@pytest.fixture
def temp_directory():
    """Create a temporary directory for file operations."""
    with tempfile.TemporaryDirectory() as temp_dir:
        yield Path(temp_dir)


@pytest.fixture
def mock_datetime(monkeypatch):
    """Mock datetime for consistent testing."""
    from datetime import datetime
    fixed_datetime = datetime(2025, 12, 9, 17, 0, 0)
    class MockDatetime:
        @staticmethod
        def now():
            return fixed_datetime
    monkeypatch.setattr("datetime.datetime", "now", MockDatetime.now)
    yield fixed_datetime


@pytest.fixture
def command_parser():
    """Create a CommandParser instance for testing."""
    try:
        from src.services.command_parser import CommandParser
        return CommandParser()
    except ImportError:
        pytest.skip("CommandParser not available for testing")


@pytest.fixture
def display_service():
    """Create a DisplayService instance for testing."""
    try:
        from src.services.display_service import DisplayService
        return DisplayService()
    except ImportError:
        pytest.skip("DisplayService not available for testing")


@pytest.fixture
def populated_task_list():
    """Create a TaskList populated with test data."""
    try:
        from src.models.task_list import TaskList
        task_list = TaskList()
        # Add some test tasks
        task_list.add_task("First task", "Description of first task")
        task_list.add_task("Second task", "Description of second task")
        task_id = task_list.add_task("Third task", "Description of third task")
        task_list.complete_task(task_id)
        return task_list
    except ImportError:
        pytest.skip("TaskList not available for testing")


@pytest.fixture
def todo_app():
    """Create a TodoApplication instance for integration testing."""
    try:
        from src.main import TodoApplication
        return TodoApplication()
    except ImportError:
        pytest.skip("TodoApplication not available for testing")


# Test markers for different test categories
pytest.mark.integration = pytest.mark.integration
pytest.mark.unit = pytest.mark.unit
pytest.mark.tdd = pytest.mark.tdd  # Special marker for TDD tests


def pytest_configure(config):
    """Custom pytest configuration."""
    config.addinivalue_line(
        "markers", "tdd: Tests written following Test-Driven Development approach"
    )
    config.addinivalue_line(
        "markers", "integration: Integration tests that test multiple components together"
    )
    config.addinivalue_line(
        "markers", "unit: Unit tests that test individual components in isolation"
    )