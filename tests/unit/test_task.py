"""Unit tests for the Task entity.

Tests follow TDD approach - these tests should FAIL before implementation,
then PASS after the Task class is properly implemented.
"""

import pytest
from datetime import datetime
from src.models.task import Task


class TestTaskInitialization:
    """Test Task initialization and constructor."""

    def test_task_initialization_with_minimal_parameters(self):
        """Test Task can be initialized with just id and title."""
        task = Task(id=1, title="Test Task")
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == ""
        assert task.completed is False
        assert isinstance(task.created_at, datetime)
        assert isinstance(task.updated_at, datetime)

    def test_task_initialization_with_all_parameters(self):
        """Test Task can be initialized with all parameters."""
        created_at = datetime(2025, 12, 9, 10, 0, 0)
        updated_at = datetime(2025, 12, 9, 11, 0, 0)

        task = Task(
            id=42,
            title="Complete Task",
            description="Task description",
            completed=True,
            created_at=created_at,
            updated_at=updated_at
        )

        assert task.id == 42
        assert task.title == "Complete Task"
        assert task.description == "Task description"
        assert task.completed is True
        assert task.created_at == created_at
        assert task.updated_at == updated_at

    def test_task_id_must_be_positive_integer(self):
        """Test task ID must be a positive integer."""
        # Valid IDs
        task1 = Task(id=1, title="Test")
        assert task1.id == 1

        task2 = Task(id=999, title="Test")
        assert task2.id == 999

    def test_task_title_must_be_non_empty_string(self):
        """Test task title must be a non-empty string."""
        # Valid titles
        task1 = Task(id=1, title="Valid Title")
        assert task1.title == "Valid Title"

        task2 = Task(id=2, title="A" * 100)  # Long but valid title
        assert task2.title == "A" * 100

    def test_task_description_optional_default_empty(self):
        """Test task description is optional and defaults to empty string."""
        task = Task(id=1, title="Test")
        assert task.description == ""

        task_with_desc = Task(id=2, title="Test", description="Description")
        assert task_with_desc.description == "Description"

    def test_task_completed_defaults_to_false(self):
        """Test task completed defaults to False."""
        task = Task(id=1, title="Test")
        assert task.completed is False

        completed_task = Task(id=2, title="Test", completed=True)
        assert completed_task.completed is True


class TestTaskStringRepresentation:
    """Test Task string representation methods."""

    def test_task_str_representation(self):
        """Test Task string representation for user display."""
        task = Task(id=1, title="Buy groceries", description="Get milk and eggs")
        expected = "1: Buy groceries"
        assert str(task) == expected

    def test_task_str_representation_with_long_title(self):
        """Test Task string representation truncates long titles."""
        long_title = "A" * 60  # Title longer than typical display
        task = Task(id=1, title=long_title)
        str_repr = str(task)
        assert str_repr.startswith("1:")
        assert long_title in str_repr

    def test_task_repr_representation(self):
        """Test Task repr representation for debugging."""
        task = Task(id=42, title="Test Task", completed=True)
        repr_str = repr(task)
        assert "Task" in repr_str
        assert "id=42" in repr_str
        assert "title='Test Task'" in repr_str
        assert "completed=True" in repr_str

    def test_task_format_for_display(self):
        """Test Task formatting for CLI display."""
        # Incomplete task
        task = Task(id=1, title="Buy groceries", description="Get milk")
        formatted = task.format_for_display()
        assert "☐" in formatted or "□" in formatted  # Unicode checkbox for incomplete
        assert "1" in formatted
        assert "Buy groceries" in formatted
        assert "Get milk" in formatted

        # Completed task
        completed_task = Task(id=2, title="Read book", description="Chapter 1", completed=True)
        formatted_completed = completed_task.format_for_display()
        assert "☑" in formatted_completed or "✓" in formatted_completed or "☒" in formatted_completed  # Unicode checkbox for complete
        assert "2" in formatted_completed
        assert "Read book" in formatted_completed


class TestTaskEquality:
    """Test Task equality comparison."""

    def test_tasks_with_same_id_are_equal(self):
        """Test tasks with same ID are considered equal."""
        task1 = Task(id=1, title="Task 1", description="Desc 1")
        task2 = Task(id=1, title="Task 2", description="Desc 2")
        assert task1 == task2

    def test_tasks_with_different_ids_are_not_equal(self):
        """Test tasks with different IDs are not equal."""
        task1 = Task(id=1, title="Same Title")
        task2 = Task(id=2, title="Same Title")
        assert task1 != task2

    def test_task_not_equal_to_non_task(self):
        """Test task is not equal to non-Task objects."""
        task = Task(id=1, title="Test")
        assert task != "not a task"
        assert task != 1
        assert task != None


class TestTaskModification:
    """Test Task modification methods."""

    def test_mark_as_completed(self):
        """Test marking a task as completed."""
        task = Task(id=1, title="Test Task")
        assert task.completed is False

        # Small delay to ensure timestamp difference
        import time
        time.sleep(0.001)

        task.mark_as_completed()
        assert task.completed is True
        assert task.updated_at > task.created_at

    def test_mark_as_completed_already_completed(self):
        """Test marking an already completed task."""
        task = Task(id=1, title="Test Task", completed=True)
        original_updated_at = task.updated_at

        task.mark_as_completed()
        assert task.completed is True
        # Note: May or may not update timestamp if already completed

    def test_mark_as_incomplete(self):
        """Test marking a task as incomplete."""
        task = Task(id=1, title="Test Task", completed=True)
        assert task.completed is True

        # Small delay to ensure timestamp difference
        import time
        time.sleep(0.001)

        task.mark_as_incomplete()
        assert task.completed is False
        assert task.updated_at > task.created_at

    def test_mark_as_incomplete_already_incomplete(self):
        """Test marking an already incomplete task."""
        task = Task(id=1, title="Test Task", completed=False)
        original_updated_at = task.updated_at

        task.mark_as_incomplete()
        assert task.completed is False

    def test_update_title(self):
        """Test updating task title."""
        task = Task(id=1, title="Original Title")
        original_updated_at = task.updated_at

        # Small delay to ensure timestamp difference
        import time
        time.sleep(0.001)

        task.update_title("New Title")
        assert task.title == "New Title"
        assert task.updated_at > original_updated_at

    def test_update_description(self):
        """Test updating task description."""
        task = Task(id=1, title="Test Task", description="Original")
        original_updated_at = task.updated_at

        # Small delay to ensure timestamp difference
        import time
        time.sleep(0.001)

        task.update_description("New Description")
        assert task.description == "New Description"
        assert task.updated_at > original_updated_at

    def test_update_description_to_empty(self):
        """Test updating description to empty string."""
        task = Task(id=1, title="Test Task", description="Non-empty")

        task.update_description("")
        assert task.description == ""


class TestTaskValidation:
    """Test Task validation and edge cases."""

    def test_task_with_id_zero_raises_error(self):
        """Test that task ID cannot be zero."""
        with pytest.raises(ValueError, match="Task ID must be a positive integer"):
            Task(id=0, title="Test")

    def test_task_with_negative_id_raises_error(self):
        """Test that task ID cannot be negative."""
        with pytest.raises(ValueError, match="Task ID must be a positive integer"):
            Task(id=-1, title="Test")

    def test_task_with_empty_title_raises_error(self):
        """Test that task title cannot be empty."""
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            Task(id=1, title="")

    def test_task_with_whitespace_only_title_raises_error(self):
        """Test that task title cannot be whitespace only."""
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            Task(id=1, title="   ")

    def test_task_with_non_string_title_raises_error(self):
        """Test that task title must be a string."""
        with pytest.raises(TypeError, match="Task title must be a string"):
            Task(id=1, title=123)

    def test_task_with_non_string_description_raises_error(self):
        """Test that task description must be a string."""
        with pytest.raises(TypeError, match="Task description must be a string"):
            Task(id=1, title="Test", description=123)

    def test_task_with_non_bool_completed_raises_error(self):
        """Test that task completed must be a boolean."""
        with pytest.raises(TypeError, match="Task completed must be a boolean"):
            Task(id=1, title="Test", completed="yes")

    def test_task_title_length_limit(self):
        """Test task title length is reasonable."""
        # Very long title should be handled gracefully
        very_long_title = "A" * 1000
        task = Task(id=1, title=very_long_title)
        assert len(task.title) == 1000

    def test_task_description_length_limit(self):
        """Test task description length is reasonable."""
        # Very long description should be handled gracefully
        very_long_desc = "B" * 5000
        task = Task(id=1, title="Test", description=very_long_desc)
        assert len(task.description) == 5000


class TestTaskTimestamps:
    """Test Task timestamp functionality."""

    def test_auto_generated_timestamps(self):
        """Test that timestamps are auto-generated when not provided."""
        before_creation = datetime.now()
        task = Task(id=1, title="Test")
        after_creation = datetime.now()

        assert before_creation <= task.created_at <= after_creation
        assert before_creation <= task.updated_at <= after_creation
        assert task.created_at == task.updated_at

    def test_provided_timestamps_maintained(self):
        """Test that provided timestamps are maintained."""
        created_at = datetime(2025, 1, 1, 12, 0, 0)
        updated_at = datetime(2025, 1, 2, 12, 0, 0)

        task = Task(
            id=1,
            title="Test",
            created_at=created_at,
            updated_at=updated_at
        )

        assert task.created_at == created_at
        assert task.updated_at == updated_at

    def test_updated_at_changes_on_modification(self):
        """Test that updated_at timestamp changes when task is modified."""
        task = Task(id=1, title="Original Title")
        original_updated_at = task.updated_at

        # Small delay to ensure timestamp difference
        import time
        time.sleep(0.001)

        task.update_title("New Title")
        assert task.updated_at > original_updated_at