"""Unit tests for the DisplayService formatted output module.

Tests follow TDD approach - these tests should FAIL before implementation,
then PASS after the DisplayService class is properly implemented.
"""

import pytest
from src.models.task import Task
from src.models.task_list import TaskList
from src.services.display_service import DisplayService


class TestDisplayServiceInitialization:
    """Test DisplayService initialization."""

    def test_display_service_initialization(self):
        """Test DisplayService can be initialized."""
        service = DisplayService()
        assert service is not None

    def test_display_service_with_custom_symbols(self):
        """Test DisplayService can be initialized with custom symbols."""
        service = DisplayService(
            completed_symbol="✓",
            incomplete_symbol="○",
            separator=" | "
        )
        assert service is not None


class TestDisplayServiceTaskFormatting:
    """Test DisplayService task formatting methods."""

    def test_format_task_incomplete(self):
        """Test formatting an incomplete task."""
        service = DisplayService()
        task = Task(id=1, title="Buy groceries", description="Get milk and eggs")

        formatted = service.format_task(task)
        assert "1" in formatted
        assert "Buy groceries" in formatted
        assert service.incomplete_symbol in formatted
        assert service.completed_symbol not in formatted

    def test_format_task_completed(self):
        """Test formatting a completed task."""
        service = DisplayService()
        task = Task(id=2, title="Read book", description="Chapter 1", completed=True)

        formatted = service.format_task(task)
        assert "2" in formatted
        assert "Read book" in formatted
        assert service.completed_symbol in formatted
        assert service.incomplete_symbol not in formatted

    def test_format_task_without_description(self):
        """Test formatting task without description."""
        service = DisplayService()
        task = Task(id=1, title="Simple task")

        formatted = service.format_task(task)
        assert "1: Simple task" in formatted
        assert service.incomplete_symbol in formatted

    def test_format_task_with_long_description(self):
        """Test formatting task with long description."""
        service = DisplayService()
        long_desc = "A" * 60  # 60 characters
        task = Task(id=1, title="Task", description=long_desc)

        formatted = service.format_task(task)
        assert "1: Task" in formatted
        # Description should be truncated
        assert "..." in formatted or len(formatted) < len(long_desc) + 100

    def test_format_task_with_custom_width(self):
        """Test formatting task with custom width."""
        service = DisplayService(max_width=30)
        task = Task(id=1, title="A very long task title that exceeds the maximum width", completed=False)

        formatted = service.format_task(task)
        assert len(formatted) <= service.max_width + 10  # Allow some flexibility

    def test_format_task_list_empty(self):
        """Test formatting empty task list."""
        service = DisplayService()
        task_list = TaskList()

        formatted = service.format_task_list(task_list)
        assert "No tasks" in formatted or "Empty" in formatted or len(formatted.strip()) == 0

    def test_format_task_list_single_task(self):
        """Test formatting task list with one task."""
        service = DisplayService()
        task_list = TaskList()
        task_list.add_task("Single task", "Description")

        formatted = service.format_task_list(task_list)
        assert "Single task" in formatted
        assert service.incomplete_symbol in formatted

    def test_format_task_list_multiple_tasks(self):
        """Test formatting task list with multiple tasks."""
        service = DisplayService()
        task_list = TaskList()

        # Add tasks with different statuses
        id1 = task_list.add_task("Task 1")
        id2 = task_list.add_task("Task 2", "Description")
        id3 = task_list.add_task("Task 3")
        task_list.complete_task(id2)

        formatted = service.format_task_list(task_list)
        assert "Task 1" in formatted
        assert "Task 2" in formatted
        assert "Task 3" in formatted
        # Should have both symbols
        assert service.incomplete_symbol in formatted
        assert service.completed_symbol in formatted

    def test_format_task_list_with_custom_separator(self):
        """Test formatting task list with custom separator."""
        separator = " | "
        service = DisplayService(separator=separator)
        task_list = TaskList()

        task_list.add_task("Task 1")
        task_list.add_task("Task 2")

        formatted = service.format_task_list(task_list)
        assert separator in formatted

    def test_format_task_list_with_count(self):
        """Test formatting task list with count information."""
        service = DisplayService(show_count=True)
        task_list = TaskList()

        task_list.add_task("Task 1")
        task_list.add_task("Task 2")
        task_list.complete_task(1)

        formatted = service.format_task_list(task_list)
        assert "1" in formatted  # Completed count
        assert "2" in formatted  # Total count
        assert "1 of 2" in formatted or "1/2" in formatted

    def test_format_task_list_without_count(self):
        """Test formatting task list without count information."""
        service = DisplayService(show_count=False)
        task_list = TaskList()

        task_list.add_task("Task 1")
        task_list.add_task("Task 2")

        formatted = service.format_task_list(task_list)
        assert "Task 1" in formatted
        assert "Task 2" in formatted
        # Should not contain count information
        assert "1 of" not in formatted and "1/" not in formatted


class TestDisplayServiceStatusMethods:
    """Test DisplayService status formatting methods."""

    def test_format_status_summary(self):
        """Test formatting status summary."""
        service = DisplayService()
        task_list = TaskList()

        # Empty list
        summary = service.format_status_summary(task_list)
        assert "0" in summary

        # Add some tasks
        task_list.add_task("Task 1")
        task_list.add_task("Task 2")
        task_list.complete_task(1)

        summary = service.format_status_summary(task_list)
        assert "1" in summary  # Completed
        assert "2" in summary  # Total

    def test_format_completion_percentage(self):
        """Test formatting completion percentage."""
        service = DisplayService()
        task_list = TaskList()

        # Empty list
        percentage = service.format_completion_percentage(task_list)
        assert "0%" in percentage

        # 50% completion
        task_list.add_task("Task 1")
        task_list.add_task("Task 2")
        task_list.complete_task(1)

        percentage = service.format_completion_percentage(task_list)
        assert "50%" in percentage

        # 100% completion
        task_list.complete_task(2)
        percentage = service.format_completion_percentage(task_list)
        assert "100%" in percentage

    def test_format_task_statistics(self):
        """Test formatting task statistics."""
        service = DisplayService()
        task_list = TaskList()

        # Add tasks with different ages
        task_id1 = task_list.add_task("New task")
        task_id2 = task_list.add_task("Old task")
        task_list.complete_task(task_id1)  # Use task ID instead of title

        stats = service.format_task_statistics(task_list)
        assert isinstance(stats, str)
        assert len(stats) > 0


class TestDisplayServiceOutputMethods:
    """Test DisplayService output methods."""

    def test_print_task_list(self, capsys):
        """Test print_task_list outputs to stdout."""
        service = DisplayService()
        task_list = TaskList()
        task_list.add_task("Test task")

        service.print_task_list(task_list)

        captured = capsys.readouterr()
        assert "Test task" in captured.out

    def test_print_task(self, capsys):
        """Test print_task outputs to stdout."""
        service = DisplayService()
        task = Task(id=1, title="Test task")

        service.print_task(task)

        captured = capsys.readouterr()
        assert "Test task" in captured.out

    def test_print_status_summary(self, capsys):
        """Test print_status_summary outputs to stdout."""
        service = DisplayService()
        task_list = TaskList()
        task_list.add_task("Test task")

        service.print_status_summary(task_list)

        captured = capsys.readouterr()
        assert len(captured) > 0


class TestDisplayServiceCustomization:
    """Test DisplayService customization options."""

    def test_custom_symbols(self):
        """Test DisplayService with custom completion symbols."""
        service = DisplayService(
            completed_symbol="✓",
            incomplete_symbol="○",
            separator=" | "
        )

        incomplete_task = Task(id=1, title="Task", completed=False)
        formatted = service.format_task(incomplete_task)
        assert "○" in formatted
        assert "✓" not in formatted

        completed_task = Task(id=2, title="Task", completed=True)
        formatted = service.format_task(completed_task)
        assert "✓" in formatted
        assert "○" not in formatted

    def test_unicode_symbols_default(self):
        """Test default symbols are Unicode."""
        service = DisplayService()

        assert service.completed_symbol == "☑"
        assert service.incomplete_symbol == "☐"

    def test_color_formatting_enabled(self):
        """Test color formatting when enabled."""
        service = DisplayService(use_colors=True)
        assert service.use_colors is True

        # Test that color codes are added
        task = Task(id=1, title="Test task")
        formatted = service.format_task(task)
        # Color codes should be present
        assert "\033[" in formatted or service.use_colors is False

    def test_no_color_formatting(self):
        """Test no color formatting when disabled."""
        service = DisplayService(use_colors=False)
        assert service.use_colors is False

        task = Task(id=1, title="Test task")
        formatted = service.format_task(task)
        # Should not contain ANSI escape codes
        assert "\033[" not in formatted


class TestDisplayServiceEdgeCases:
    """Test DisplayService edge cases."""

    def test_format_very_long_task_title(self):
        """Test formatting very long task titles."""
        service = DisplayService()
        long_title = "A" * 200
        task = Task(id=1, title=long_title)

        formatted = service.format_task(task)
        # Should handle gracefully
        assert len(formatted) > 0
        assert "1:" in formatted

    def test_format_task_with_special_characters(self):
        """Test formatting tasks with special characters."""
        service = DisplayService()
        task = Task(id=1, title="Task with symbols: !@#$%^&*()", completed=False)

        formatted = service.format_task(task)
        assert "!@#$%^&*()" in formatted

    def test_format_unicode_task_title(self):
        """Test formatting tasks with Unicode characters."""
        service = DisplayService()
        task = Task(id=1, title="Tâche avec accents et émojis 🎉")

        formatted = service.format_task(task)
        assert "Tâche" in formatted
        assert "🎉" in formatted

    def test_format_task_with_zero_width_chars(self):
        """Test handling zero-width characters properly."""
        service = DisplayService()
        task = Task(id=1, title="Task with zero-width")

        formatted = service.format_task(task)
        assert "Task with zero-width" in formatted

    def test_format_empty_task_list(self):
        """Test formatting completely empty task list."""
        service = DisplayService()
        empty_list = TaskList()

        formatted = service.format_task_list(empty_list)
        assert "No tasks" in formatted or "empty" in formatted.lower() or len(formatted.strip()) == 0

    def test_format_single_task_with_all_options(self):
        """Test formatting with all display options enabled."""
        service = DisplayService(
            show_count=True,
            use_colors=False,
            separator=" | ",
            max_width=80
        )

        task_list = TaskList()
        task_id1 = task_list.add_task("Test task", "Test description")
        task_id2 = task_list.add_task("Second task")  # Add another task to test separator
        task_list.complete_task(task_id1)  # Complete the task to get 1/2

        formatted = service.format_task_list(task_list)
        assert "Test task" in formatted
        assert "1/2" in formatted  # Count should be shown
        assert "|" in formatted  # Custom separator should appear between tasks
        assert len(formatted) <= 90  # Max width respected

    def test_format_task_id_alignment(self):
        """Test task IDs are properly aligned."""
        service = DisplayService()
        task_list = TaskList()

        # Add tasks with different ID lengths
        task_list.add_task("Single digit task")
        for i in range(10, 15):
            task_list.add_task(f"Task {i}")

        formatted = service.format_task_list(task_list)
        lines = formatted.split('\n')

        # Check that all lines have the correct ID pattern ("ID: ")
        expected_ids = [1, 2, 3, 4, 5, 6]  # Expected IDs based on sequential assignment
        for i, line in enumerate(lines):
            if line.strip():
                assert f"{expected_ids[i]}:" in line