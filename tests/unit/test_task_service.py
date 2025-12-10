"""Unit tests for the TaskService business logic layer.

Tests follow TDD approach - these tests should FAIL before implementation,
then PASS after the TaskService class is properly implemented.
"""

import pytest
from datetime import datetime
from src.services.task_service import TaskService
from src.models.task import Task
from src.models.task_list import TaskList
from src.lib.exceptions import ValidationError, TaskNotFoundError, TodoError


class TestTaskServiceInitialization:
    """Test TaskService initialization."""

    def test_task_service_initialization_default(self):
        """Test TaskService can be initialized with default TaskList."""
        service = TaskService()
        assert service is not None
        assert service.task_list is not None
        assert isinstance(service.task_list, TaskList)

    def test_task_service_initialization_with_task_list(self):
        """Test TaskService can be initialized with provided TaskList."""
        task_list = TaskList()
        service = TaskService(task_list)
        assert service is not None
        assert service.task_list is task_list

    def test_task_service_initialization_with_none(self):
        """Test TaskService handles None TaskList gracefully."""
        service = TaskService(None)
        assert service is not None
        assert service.task_list is not None
        assert isinstance(service.task_list, TaskList)


class TestTaskServiceAddTask:
    """Test TaskService add_task functionality."""

    def test_add_task_with_title_only(self):
        """Test adding a task with title only."""
        service = TaskService()
        task_id = service.add_task("Test task")

        assert task_id == 1
        assert service.get_task_count() == 1
        task = service.get_task(task_id)
        assert task.title == "Test task"
        assert task.description == ""
        assert task.completed is False

    def test_add_task_with_title_and_description(self):
        """Test adding a task with title and description."""
        service = TaskService()
        task_id = service.add_task("Test task", "Test description")

        assert task_id == 1
        task = service.get_task(task_id)
        assert task.title == "Test task"
        assert task.description == "Test description"

    def test_add_task_multiple_tasks(self):
        """Test adding multiple tasks gets sequential IDs."""
        service = TaskService()

        task_id1 = service.add_task("First task")
        task_id2 = service.add_task("Second task")
        task_id3 = service.add_task("Third task")

        assert task_id1 == 1
        assert task_id2 == 2
        assert task_id3 == 3
        assert service.get_task_count() == 3

    def test_add_task_with_empty_title_fails(self):
        """Test adding a task with empty title raises ValidationError."""
        service = TaskService()

        with pytest.raises(ValidationError) as exc_info:
            service.add_task("")

        assert "Title cannot be empty" in str(exc_info.value)

    def test_add_task_with_whitespace_only_title_fails(self):
        """Test adding a task with whitespace-only title raises ValidationError."""
        service = TaskService()

        with pytest.raises(ValidationError) as exc_info:
            service.add_task("   ")

        assert "Title cannot be empty" in str(exc_info.value)

    def test_add_task_with_none_title_fails(self):
        """Test adding a task with None title raises ValidationError."""
        service = TaskService()

        with pytest.raises(ValidationError):
            service.add_task(None)

    def test_add_task_with_non_string_title_fails(self):
        """Test adding a task with non-string title raises ValidationError."""
        service = TaskService()

        with pytest.raises(ValidationError):
            service.add_task(123)

    def test_add_task_with_none_description(self):
        """Test adding a task with None description treats as empty string."""
        service = TaskService()
        task_id = service.add_task("Test task", None)

        task = service.get_task(task_id)
        assert task.description == ""

    def test_add_task_with_non_string_description_fails(self):
        """Test adding a task with non-string description raises ValidationError."""
        service = TaskService()

        with pytest.raises(ValidationError):
            service.add_task("Test task", 123)

    def test_add_task_with_very_long_title(self):
        """Test adding a task with very long title."""
        service = TaskService()
        long_title = "A" * 200  # 200 characters

        # Should either succeed or fail gracefully
        try:
            task_id = service.add_task(long_title)
            assert service.get_task(task_id).title == long_title
        except (ValidationError, TodoError):
            # Acceptable to fail with validation
            pass

    def test_add_task_strips_whitespace_from_title(self):
        """Test that whitespace is stripped from title."""
        service = TaskService()
        task_id = service.add_task("  Trimmed task  ")

        task = service.get_task(task_id)
        assert task.title == "Trimmed task"


class TestTaskServiceCompleteTask:
    """Test TaskService complete_task functionality."""

    def test_complete_existing_task(self):
        """Test completing an existing task."""
        service = TaskService()
        task_id = service.add_task("Test task")

        service.complete_task(task_id)
        task = service.get_task(task_id)
        assert task.completed is True

    def test_complete_nonexistent_task_fails(self):
        """Test completing a non-existent task raises TaskNotFoundError."""
        service = TaskService()

        with pytest.raises(TaskNotFoundError):
            service.complete_task(999)

    def test_complete_already_completed_task(self):
        """Test completing an already completed task."""
        service = TaskService()
        task_id = service.add_task("Test task")
        service.complete_task(task_id)

        # Should not raise an error
        service.complete_task(task_id)
        task = service.get_task(task_id)
        assert task.completed is True

    def test_complete_task_with_invalid_id_fails(self):
        """Test completing task with invalid ID raises ValidationError."""
        service = TaskService()

        # Test negative ID
        with pytest.raises(ValidationError):
            service.complete_task(-1)

        # Test zero ID
        with pytest.raises(ValidationError):
            service.complete_task(0)

        # Test non-integer ID
        with pytest.raises(ValidationError):
            service.complete_task("abc")

    def test_complete_task_updates_timestamp(self):
        """Test that completing a task updates the timestamp."""
        service = TaskService()
        task_id = service.add_task("Test task")

        original_time = service.get_task(task_id).updated_at

        # Wait a tiny bit to ensure timestamp difference
        import time
        time.sleep(0.01)

        service.complete_task(task_id)
        updated_time = service.get_task(task_id).updated_at

        assert updated_time > original_time


class TestTaskServiceUncompleteTask:
    """Test TaskService uncomplete_task functionality."""

    def test_uncomplete_existing_task(self):
        """Test uncompleting an existing task."""
        service = TaskService()
        task_id = service.add_task("Test task")
        service.complete_task(task_id)  # First complete it

        service.uncomplete_task(task_id)
        task = service.get_task(task_id)
        assert task.completed is False

    def test_uncomplete_nonexistent_task_fails(self):
        """Test uncompleting a non-existent task raises TaskNotFoundError."""
        service = TaskService()

        with pytest.raises(TaskNotFoundError):
            service.uncomplete_task(999)

    def test_uncomplete_incomplete_task(self):
        """Test uncompleting an already incomplete task."""
        service = TaskService()
        task_id = service.add_task("Test task")

        # Should not raise an error
        service.uncomplete_task(task_id)
        task = service.get_task(task_id)
        assert task.completed is False

    def test_uncomplete_task_with_invalid_id_fails(self):
        """Test uncompleting task with invalid ID raises ValidationError."""
        service = TaskService()

        with pytest.raises(ValidationError):
            service.uncomplete_task(-1)


class TestTaskServiceUpdateTask:
    """Test TaskService update_task functionality."""

    def test_update_task_title(self):
        """Test updating task title."""
        service = TaskService()
        task_id = service.add_task("Original title")

        service.update_task(task_id, title="New title")
        task = service.get_task(task_id)
        assert task.title == "New title"

    def test_update_task_description(self):
        """Test updating task description."""
        service = TaskService()
        task_id = service.add_task("Test task", "Original description")

        service.update_task(task_id, description="New description")
        task = service.get_task(task_id)
        assert task.description == "New description"

    def test_update_task_title_and_description(self):
        """Test updating both title and description."""
        service = TaskService()
        task_id = service.add_task("Original title", "Original description")

        service.update_task(task_id, title="New title", description="New description")
        task = service.get_task(task_id)
        assert task.title == "New title"
        assert task.description == "New description"

    def test_update_nonexistent_task_fails(self):
        """Test updating a non-existent task raises TaskNotFoundError."""
        service = TaskService()

        with pytest.raises(TaskNotFoundError):
            service.update_task(999, title="New title")

    def test_update_task_with_no_parameters_fails(self):
        """Test updating task with no parameters raises ValidationError."""
        service = TaskService()
        task_id = service.add_task("Test task")

        with pytest.raises(ValidationError):
            service.update_task(task_id)

    def test_update_task_with_empty_title_fails(self):
        """Test updating task with empty title raises ValidationError."""
        service = TaskService()
        task_id = service.add_task("Test task")

        with pytest.raises(ValidationError):
            service.update_task(task_id, title="")

    def test_update_task_with_whitespace_only_title_fails(self):
        """Test updating task with whitespace-only title raises ValidationError."""
        service = TaskService()
        task_id = service.add_task("Test task")

        with pytest.raises(ValidationError):
            service.update_task(task_id, title="   ")

    def test_update_task_with_invalid_id_fails(self):
        """Test updating task with invalid ID raises ValidationError."""
        service = TaskService()

        with pytest.raises(ValidationError):
            service.update_task(-1, title="New title")


class TestTaskServiceDeleteTask:
    """Test TaskService delete_task functionality."""

    def test_delete_existing_task(self):
        """Test deleting an existing task."""
        service = TaskService()
        task_id = service.add_task("Test task")

        deleted_task = service.delete_task(task_id)
        assert deleted_task.title == "Test task"
        assert service.get_task_count() == 0

    def test_delete_nonexistent_task_fails(self):
        """Test deleting a non-existent task raises TaskNotFoundError."""
        service = TaskService()

        with pytest.raises(TaskNotFoundError):
            service.delete_task(999)

    def test_delete_task_with_invalid_id_fails(self):
        """Test deleting task with invalid ID raises ValidationError."""
        service = TaskService()

        with pytest.raises(ValidationError):
            service.delete_task(-1)

    def test_delete_task_returns_deleted_task(self):
        """Test that delete_task returns the deleted task."""
        service = TaskService()
        task_id = service.add_task("Test task", "Test description")

        deleted_task = service.delete_task(task_id)
        assert deleted_task.id == task_id
        assert deleted_task.title == "Test task"
        assert deleted_task.description == "Test description"


class TestTaskServiceQueryMethods:
    """Test TaskService query methods."""

    def test_get_all_tasks(self):
        """Test getting all tasks."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")

        tasks = service.get_all_tasks()
        assert len(tasks) == 2
        assert tasks[0].title == "Task 1"
        assert tasks[1].title == "Task 2"

    def test_get_completed_tasks(self):
        """Test getting completed tasks."""
        service = TaskService()
        task_id1 = service.add_task("Task 1")
        task_id2 = service.add_task("Task 2")
        service.complete_task(task_id1)

        completed = service.get_completed_tasks()
        assert len(completed) == 1
        assert completed[0].id == task_id1

    def test_get_incomplete_tasks(self):
        """Test getting incomplete tasks."""
        service = TaskService()
        task_id1 = service.add_task("Task 1")
        task_id2 = service.add_task("Task 2")
        service.complete_task(task_id1)

        incomplete = service.get_incomplete_tasks()
        assert len(incomplete) == 1
        assert incomplete[0].id == task_id2

    def test_get_task_count(self):
        """Test getting task count."""
        service = TaskService()
        assert service.get_task_count() == 0

        service.add_task("Task 1")
        assert service.get_task_count() == 1

        service.add_task("Task 2")
        assert service.get_task_count() == 2

    def test_get_completed_count(self):
        """Test getting completed task count."""
        service = TaskService()
        assert service.get_completed_count() == 0

        task_id = service.add_task("Task 1")
        assert service.get_completed_count() == 0

        service.complete_task(task_id)
        assert service.get_completed_count() == 1

    def test_get_incomplete_count(self):
        """Test getting incomplete task count."""
        service = TaskService()
        assert service.get_incomplete_count() == 0

        task_id = service.add_task("Task 1")
        assert service.get_incomplete_count() == 1

        service.complete_task(task_id)
        assert service.get_incomplete_count() == 0


class TestTaskServiceUtilityMethods:
    """Test TaskService utility methods."""

    def test_clear_all_tasks(self):
        """Test clearing all tasks."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")
        assert service.get_task_count() == 2

        service.clear_all_tasks()
        assert service.get_task_count() == 0

    def test_task_exists(self):
        """Test checking if task exists."""
        service = TaskService()
        task_id = service.add_task("Test task")

        assert service.task_exists(task_id) is True
        assert service.task_exists(999) is False

    def test_search_tasks_by_title(self):
        """Test searching tasks by title."""
        service = TaskService()
        service.add_task("Buy groceries")
        service.add_task("Call mom")
        service.add_task("Grocery shopping list")
        service.add_task("Grocery items")

        results = service.search_tasks("grocery")
        assert len(results) == 2  # "Grocery shopping list" and "Grocery items"
        assert all("grocery" in task.title.lower() for task in results)

    def test_search_tasks_by_description(self):
        """Test searching tasks by description."""
        service = TaskService()
        service.add_task("Task 1", "Important meeting tomorrow")
        service.add_task("Task 2", "Regular chore")
        service.add_task("Task 3", "Meeting notes")

        results = service.search_tasks("meeting")
        assert len(results) == 2

    def test_search_tasks_with_empty_query_fails(self):
        """Test searching with empty query raises ValidationError."""
        service = TaskService()

        with pytest.raises(ValidationError):
            service.search_tasks("")

    def test_search_tasks_with_whitespace_only_query_fails(self):
        """Test searching with whitespace-only query raises ValidationError."""
        service = TaskService()

        with pytest.raises(ValidationError):
            service.search_tasks("   ")

    def test_get_task_statistics(self):
        """Test getting task statistics."""
        service = TaskService()

        stats = service.get_task_statistics()
        assert stats["total_tasks"] == 0
        assert stats["completed_tasks"] == 0
        assert stats["incomplete_tasks"] == 0
        assert stats["completion_percentage"] == 0.0

        # Add some tasks
        task_id1 = service.add_task("Task 1")
        task_id2 = service.add_task("Task 2")
        service.complete_task(task_id1)

        stats = service.get_task_statistics()
        assert stats["total_tasks"] == 2
        assert stats["completed_tasks"] == 1
        assert stats["incomplete_tasks"] == 1
        assert stats["completion_percentage"] == 50.0


class TestTaskServiceErrorHandling:
    """Test TaskService error handling."""

    def test_error_handling_for_corrupted_data(self):
        """Test error handling for potentially corrupted data."""
        service = TaskService()

        # Various invalid inputs should raise appropriate errors
        with pytest.raises(ValidationError):
            service.add_task(123)

        with pytest.raises(ValidationError):
            service.complete_task("invalid")

        with pytest.raises(TaskNotFoundError):
            service.get_task(999)

    def test_service_resilience(self):
        """Test that service is resilient to various edge cases."""
        service = TaskService()

        # Should handle empty service gracefully
        assert service.get_task_count() == 0
        assert len(service.get_all_tasks()) == 0
        assert service.get_task_statistics()["completion_percentage"] == 0.0