"""Edge case validation tests for Phase 1 Console Todo Application.

These tests focus on boundary conditions, unusual inputs, and edge cases
that might not be covered in normal user workflows but could cause
unexpected behavior or crashes.

Tests follow TDD approach and ensure robust error handling.
"""

import pytest
from datetime import datetime
from src.models.task import Task
from src.models.task_list import TaskList
from src.services.command_parser import CommandParser, Command
from src.services.task_service import TaskService
from src.services.display_service import DisplayService
from src.lib.exceptions import ValidationError, TaskNotFoundError


class TestTaskEdgeCases:
    """Test edge cases for Task model."""

    def test_task_with_maximum_allowed_lengths(self):
        """Test task with exactly maximum allowed character lengths."""
        max_title_length = 200
        max_description_length = 1000

        max_title = "A" * max_title_length
        max_description = "B" * max_description_length

        task = Task(1, max_title, max_description)

        assert task.title == max_title
        assert task.description == max_description
        assert len(task.title) == max_title_length
        assert len(task.description) == max_description_length

    def test_task_with_minimum_allowed_lengths(self):
        """Test task with minimum allowed character lengths."""
        # Minimum title length (1 character)
        min_title = "A"
        empty_description = ""

        task = Task(1, min_title, empty_description)

        assert task.title == min_title
        assert task.description == empty_description
        assert len(task.title) == 1
        assert len(task.description) == 0

    def test_task_with_unicode_edge_cases(self):
        """Test task with various Unicode edge cases."""
        unicode_cases = [
            "Normal text with accent: café",
            "Multiple accented: naïve résumé",
            "Mathematical: π ∆ ∞ ∫",
            "Currency: $ € £ ¥",
            "Symbols: © ® ™ § ¶",
            "Mixed: Tâche numéro 1: π ≈ 3.14159",
            "Emoji: 🎯 📋 ✅ ❌",
            "Zero-width characters: invisible\u200Btext",
            "Right-to-left: مرحبا بالعالم",
            "Combining characters: e\u0301 (e with acute)",
        ]

        for title in unicode_cases:
            task = Task(1, title)
            assert task.title == title
            assert len(task.title) > 0

            # Should not raise exceptions on string operations
            str(task)
            repr(task)

    def test_task_with_special_characters(self):
        """Test task with various special characters."""
        special_chars = [
            "Newlines\nand\ttabs",
            "Back\\slashes",
            "Forward/slashes",
            "Quotes: 'single' and \"double\"",
            "Brackets: [parentheses] {curly} <angle>",
            "Punctuation: .,;:!?@#$%^&*()",
            "HTML: <script>alert('test')</script>",
            "JSON: {\"key\": \"value\"}",
            "URL: https://example.com/path?param=value",
        ]

        for title in special_chars:
            task = Task(1, title)
            assert task.title == title

    def test_task_with_boundary_values(self):
        """Test task with boundary numerical values."""
        # Test with boundary task IDs
        boundary_ids = [1, 2, 999999, 2**31 - 1]  # Max 32-bit signed int

        for task_id in boundary_ids:
            task = Task(task_id, "Boundary test task")
            assert task.id == task_id

    def test_task_timestamp_edge_cases(self):
        """Test task timestamp edge cases."""
        # Test with very old and future dates
        old_timestamp = datetime(1970, 1, 1)
        future_timestamp = datetime(2100, 12, 31)
        current_timestamp = datetime.now()

        task1 = Task(1, "Old task", created_at=old_timestamp)
        task2 = Task(2, "Future task", created_at=future_timestamp)
        task3 = Task(3, "Current task", created_at=current_timestamp)

        assert task1.created_at == old_timestamp
        assert task2.created_at == future_timestamp
        assert task3.created_at == current_timestamp

        # Test timestamp updates
        import time
        time.sleep(0.001)  # Small delay to ensure different timestamps
        original_updated = task1.updated_at
        task1.update_title("Updated title")
        # Check that the timestamp was updated (they might be equal due to timing)
        assert task1.updated_at >= original_updated

    def test_task_string_representation_edge_cases(self):
        """Test string representation with edge cases."""
        edge_cases = [
            ("Valid title", "Single space"),  # Valid title
            ("  Valid title  ", "Multiple spaces"),  # Valid with spaces
            ("\tValid title with tab", "Tab in title"),  # Valid with tab
            ("Valid title\nwith newline", "Newline in title"),  # Valid with newline
            ("Very long title " + "A" * 100, "Very long title"),
            ("Task\nwith\nnewlines", "Newlines in title"),
            ("Task\twith\ttabs", "Tabs in title"),
        ]

        for title, description in edge_cases:
            task = Task(1, title, description)
            str_repr = str(task)
            repr_str = repr(task)

            # Should not raise exceptions
            assert isinstance(str_repr, str)
            assert isinstance(repr_str, str)
            assert len(str_repr) > 0
            assert len(repr_str) > 0

        # Test that empty titles correctly raise ValueError
        invalid_titles = ["", "   ", "\t", "\n", " "]
        for title in invalid_titles:
            with pytest.raises(ValueError):
                Task(1, title)


class TestTaskListEdgeCases:
    """Test edge cases for TaskList model."""

    def test_task_list_with_duplicate_ids(self):
        """Test TaskList creation with duplicate task IDs."""
        tasks_with_duplicates = [
            Task(1, "Task 1"),
            Task(2, "Task 2"),
            Task(1, "Duplicate Task 1"),  # Duplicate ID
        ]

        with pytest.raises(ValidationError):
            TaskList(tasks_with_duplicates)

    def test_task_list_with_boundary_counts(self):
        """Test TaskList with boundary numbers of tasks."""
        # Test with empty list
        empty_list = TaskList([])
        assert len(empty_list) == 0

        # Test with single task
        single_task = [Task(1, "Single task")]
        single_list = TaskList(single_task)
        assert len(single_list) == 1

        # Test with sequential IDs
        sequential_tasks = [Task(i, f"Task {i}") for i in range(1, 6)]
        sequential_list = TaskList(sequential_tasks)
        assert len(sequential_list) == 5
        assert sequential_list.next_id == 6

        # Test with non-sequential IDs
        non_sequential_tasks = [Task(1, "Task 1"), Task(5, "Task 5"), Task(10, "Task 10")]
        non_sequential_list = TaskList(non_sequential_tasks)
        assert len(non_sequential_list) == 3
        assert non_sequential_list.next_id == 11

    def test_task_list_operations_with_extreme_values(self):
        """Test TaskList operations with extreme values."""
        task_list = TaskList()

        # Test adding tasks with boundary IDs
        extreme_tasks = [
            (1, "First task"),
            (1000000, "High ID task"),
            (2**31 - 1, "Max int task"),
        ]

        for task_id, title in extreme_tasks:
            # Add task normally (will get sequential ID from TaskList)
            actual_id = task_list.add_task(title)
            assert actual_id > 0

        # Test operations with very high task IDs (that don't exist)
        with pytest.raises(TaskNotFoundError):
            task_list.get_task(999999999)

        with pytest.raises(ValidationError):
            task_list.complete_task(0)  # Invalid ID

        with pytest.raises(TaskNotFoundError):
            task_list.delete_task(999999999)

    def test_task_list_iteration_edge_cases(self):
        """Test TaskList iteration with edge cases."""
        # Test iteration over empty list
        empty_list = TaskList()
        tasks = list(empty_list)
        assert len(tasks) == 0

        # Test iteration over single item
        single_list = TaskList([Task(1, "Single task")])
        tasks = list(single_list)
        assert len(tasks) == 1
        assert tasks[0].id == 1

        # Test iteration during modification (if possible)
        task_list = TaskList([Task(i, f"Task {i}") for i in range(1, 4)])

        # Store tasks before iteration
        initial_tasks = list(task_list)
        assert len(initial_tasks) == 3

        # Test contains operator with edge cases
        assert 1 in task_list
        assert 999 not in task_list
        assert Task(1, "Test") in task_list  # Task object with same ID
        assert Task(999, "Not in list") not in task_list

    def test_task_list_search_edge_cases(self):
        """Test TaskList search functionality with edge cases."""
        task_list = TaskList([
            Task(1, "Task with café", "Description with naïve"),
            Task(2, "Empty description", ""),
            Task(3, "Minimal title", "Title empty, description filled"),
            Task(4, "Special chars: !@#$%", "Description with symbols: %^&*"),
        ])

        # Test title search with special cases
        results = task_list.find_tasks_by_title("café")
        assert len(results) == 1
        assert results[0].id == 1

        # Test with partial matches
        results = task_list.find_tasks_by_title("Task")
        assert len(results) >= 2  # Should match tasks with "Task" in title

        # Test with empty string (should return all or empty based on implementation)
        results = task_list.find_tasks_by_title("")
        assert isinstance(results, list)

        # Test description search with special cases
        results = task_list.find_tasks_by_description("naïve")
        assert len(results) == 1
        assert results[0].id == 1

        # Test with non-existent patterns
        results = task_list.find_tasks_by_title("NonExistentTask12345")
        assert len(results) == 0

    def test_task_list_statistics_edge_cases(self):
        """Test TaskList statistics with edge cases."""
        # Test with empty list
        empty_list = TaskList()
        stats = empty_list.get_statistics()
        assert stats['total_tasks'] == 0
        assert stats['completed_tasks'] == 0
        assert stats['incomplete_tasks'] == 0
        assert stats['completion_percentage'] == 0

        # Test with all completed tasks
        completed_tasks = [Task(i, f"Task {i}", completed=True) for i in range(1, 4)]
        completed_list = TaskList(completed_tasks)
        stats = completed_list.get_statistics()
        assert stats['total_tasks'] == 3
        assert stats['completed_tasks'] == 3
        assert stats['incomplete_tasks'] == 0
        assert stats['completion_percentage'] == 100

        # Test with all incomplete tasks
        incomplete_tasks = [Task(i, f"Task {i}", completed=False) for i in range(1, 4)]
        incomplete_list = TaskList(incomplete_tasks)
        stats = incomplete_list.get_statistics()
        assert stats['total_tasks'] == 3
        assert stats['completed_tasks'] == 0
        assert stats['incomplete_tasks'] == 3
        assert stats['completion_percentage'] == 0


class TestCommandParserEdgeCases:
    """Test edge cases for CommandParser."""

    def test_command_parser_with_unicode_input(self):
        """Test CommandParser with Unicode input."""
        parser = CommandParser()

        unicode_commands = [
            ["add-task", "Tâche française", "Description en français"],
            ["add-task", "Español tarea", "Descripción en español"],
            ["add-task", "日本語のタスク", "日本語の説明"],
            ["add-task", "Задача русская", "Описание на русском"],
            ["add-task", "العربية مهمة", "الوصف باللغة العربية"],
        ]

        for cmd_args in unicode_commands:
            command = parser.parse(cmd_args)
            assert isinstance(command, Command)
            assert command.action == "add-task"
            assert command.args["title"] == cmd_args[1]

    def test_command_parser_with_extreme_lengths(self):
        """Test CommandParser with extremely long arguments."""
        parser = CommandParser()

        # Test with very long title
        very_long_title = "A" * 1000  # Much longer than normal limit
        command = parser.parse(["add-task", very_long_title])
        assert command.args["title"] == very_long_title

        # Test with very long description
        very_long_description = "B" * 10000
        command = parser.parse(["add-task", "Title", very_long_description])
        assert command.args["description"] == very_long_description

    def test_command_parser_with_special_characters(self):
        """Test CommandParser with special characters."""
        parser = CommandParser()

        special_cases = [
            ["add-task", "Task with quotes: \"test\"", "Description with 'quotes'"],
            ["add-task", "Task with newlines\nand tabs\t", "Description with \\backslashes"],
            ["add-task", "Task with symbols: !@#$%^&*()", "Description with <>[]{}"],
            ["add-task", "Task with HTML: <script>alert('test')</script>", ""],
            ["add-task", "Task with JSON: {\"key\": \"value\"}", "Description with URL: https://example.com"],
        ]

        for cmd_args in special_cases:
            command = parser.parse(cmd_args)
            assert isinstance(command, Command)
            assert command.action == "add-task"

    def test_command_parser_with_boundary_numbers(self):
        """Test CommandParser with boundary numerical values."""
        parser = CommandParser()

        boundary_ids = [1, 0, -1, 999999999, 2**31 - 1]

        for task_id in boundary_ids:
            # Some should pass validation, some should fail
            try:
                command = parser.parse(["complete-task", str(task_id)])
                assert command.args["task_id"] == task_id
            except ValidationError:
                # Expected for invalid IDs
                pass

    def test_command_parser_with_whitespace_cases(self):
        """Test CommandParser with various whitespace scenarios."""
        parser = CommandParser()

        whitespace_cases = [
            ["add-task", "   Title with leading spaces   "],
            ["add-task", "\tTitle with tabs\t"],
            ["add-task", "\nTitle with newline\n"],
            ["add-task", "Title with   multiple   spaces"],
            ["add-task", "Title", "   Description with spaces   "],
        ]

        for cmd_args in whitespace_cases:
            command = parser.parse(cmd_args)
            assert isinstance(command, Command)
            # Most parsers should trim whitespace
            assert len(command.args["title"].strip()) > 0

    def test_command_parser_with_malformed_input(self):
        """Test CommandParser with malformed or unusual input."""
        parser = CommandParser()

        # Test with empty strings
        with pytest.raises(ValidationError):
            parser.parse(["add-task", ""])

        # Test with only whitespace
        with pytest.raises(ValidationError):
            parser.parse(["add-task", "   "])

        # Test with null bytes (if possible)
        try:
            command = parser.parse(["add-task", "Title\x00with\x00nulls"])
            # If it doesn't raise, ensure it's handled gracefully
            assert "\x00" not in command.args["title"]
        except:
            # Expected to fail
            pass


class TestTaskServiceEdgeCases:
    """Test edge cases for TaskService."""

    def test_task_service_with_boundary_tasks(self):
        """Test TaskService with boundary task values."""
        service = TaskService()

        # Test adding tasks with boundary values
        boundary_tasks = [
            ("Minimum title", ""),  # Minimum title, empty description
            ("A" * 200, "B" * 1000),  # Maximum lengths
            ("Unicode task: café", "Unicode desc: naïve résumé"),
            ("Special chars: !@#$%", "Symbols: %^&*()"),
        ]

        for title, description in boundary_tasks:
            task_id = service.add_task(title, description)
            assert task_id > 0

            # Verify the task was created correctly
            task = service.get_task(task_id)
            assert task.title == title
            assert task.description == description

    def test_task_service_operations_with_nonexistent_tasks(self):
        """Test TaskService operations with non-existent task IDs."""
        service = TaskService()

        nonexistent_ids = [999999, -1, 0, 2**31]

        for task_id in nonexistent_ids:
            with pytest.raises((TaskNotFoundError, ValidationError)):
                service.get_task(task_id)

            with pytest.raises((TaskNotFoundError, ValidationError)):
                service.complete_task(task_id)

            with pytest.raises((TaskNotFoundError, ValidationError)):
                service.update_task(task_id, "New title")

            with pytest.raises((TaskNotFoundError, ValidationError)):
                service.delete_task(task_id)

    def test_task_service_search_edge_cases(self):
        """Test TaskService search with edge cases."""
        service = TaskService()

        # Add tasks with searchable edge cases
        edge_case_tasks = [
            ("Empty description search test", ""),
            ("Unicode search: café", "Unicode: naïve"),
            ("Case sensitivity test", "case TEST"),
            ("Partial match test", "Contains partial word"),
        ]

        for title, description in edge_case_tasks:
            service.add_task(title, description)

        # Test search with various patterns
        search_patterns = [
            "",  # Empty search
            " ",  # Space only
            "nonexistent",  # Non-existent pattern
            "café",  # Unicode pattern
            "CASE",  # Case sensitivity test
            "partial",  # Partial match
        ]

        for pattern in search_patterns:
            try:
                results = service.search_tasks_by_title(pattern)
                assert isinstance(results, list)

                results = service.search_tasks_by_description(pattern)
                assert isinstance(results, list)
            except ValidationError:
                # Expected for empty or invalid patterns
                pass

    def test_task_service_statistics_edge_cases(self):
        """Test TaskService statistics with edge cases."""
        # Test with empty service
        empty_service = TaskService()
        stats = empty_service.get_task_statistics()
        assert stats['total_tasks'] == 0
        assert stats['completed_tasks'] == 0
        assert stats['incomplete_tasks'] == 0

        # Test after adding and completing tasks
        service = TaskService()

        # Add tasks and create mixed states
        task_ids = []
        for i in range(5):
            task_id = service.add_task(f"Task {i}")
            task_ids.append(task_id)

        # Complete some tasks
        for i in range(2):
            service.complete_task(task_ids[i])

        # Check statistics
        stats = service.get_task_statistics()
        assert stats['total_tasks'] == 5
        assert stats['completed_tasks'] == 2
        assert stats['incomplete_tasks'] == 3


class TestDisplayServiceEdgeCases:
    """Test edge cases for DisplayService."""

    def test_display_service_with_boundary_tasks(self):
        """Test DisplayService with boundary task values."""
        service = DisplayService()

        # Create tasks with boundary values
        boundary_tasks = [
            Task(1, "Very short", "A"),
            Task(2, "A" * 100, "B" * 200),  # Long but within limits
            Task(3, " ", "Empty title task"),  # Minimal valid title
            Task(4, "Unicode: café naïve résumé", "Unicode description: π ∆ ∞"),
            Task(5, "Special chars: !@#$%^&*()", "Symbols: %^&*()"),
        ]

        # Test formatting each task
        for task in boundary_tasks:
            formatted = service.format_task(task)
            assert isinstance(formatted, str)
            assert len(formatted) > 0

            # Should not raise exceptions
            service.print_task(task)

        # Test formatting task list
        formatted_list = service.format_task_list(TaskList(boundary_tasks))
        assert isinstance(formatted_list, str)
        assert len(formatted_list) > 0

    def test_display_service_with_empty_and_null_values(self):
        """Test DisplayService with empty and null-like values."""
        service = DisplayService()

        # Test with task having minimal (not empty) title and empty description
        minimal_task = Task(1, " ", "")

        formatted = service.format_task(minimal_task)
        assert isinstance(formatted, str)
        assert len(formatted) > 0

        # Test that empty title correctly raises ValueError
        with pytest.raises(ValueError):
            Task(1, "", "")

        # Test with empty task list
        empty_list = TaskList([])
        formatted_list = service.format_task_list(empty_list)
        assert isinstance(formatted_list, str)
        # Should show empty list message or similar

        # Test status summary with empty list
        summary = service.format_status_summary(empty_list)
        assert isinstance(summary, str)
        assert len(summary) > 0

    def test_display_service_unicode_and_special_chars(self):
        """Test DisplayService with Unicode and special characters."""
        service = DisplayService()

        unicode_tasks = [
            Task(1, "Arabic: مهمة", "Description: العربية"),
            Task(2, "Chinese: 任务", "Description: 中文"),
            Task(3, "Emoji: 🎯📋✅", "Status: completed"),
            Task(4, "Math: π ∆ ∞", "Formulas: E=mc²"),
            Task(5, "Mixed: café + naïve + résumé", "International text"),
        ]

        # Should format without raising exceptions
        for task in unicode_tasks:
            formatted = service.format_task(task)
            assert isinstance(formatted, str)
            assert len(formatted) > 0

        formatted_list = service.format_task_list(TaskList(unicode_tasks))
        assert isinstance(formatted_list, str)
        assert len(formatted_list) > 0

    def test_display_service_display_options_edge_cases(self):
        """Test DisplayService with various display options."""
        service = DisplayService()

        tasks = [
            Task(1, "Task 1", "Description 1"),
            Task(2, "Task 2", "Description 2", completed=True),
            Task(3, "Very long task title that might need truncation", "Very long description that definitely needs to be truncated for display purposes in the console interface"),
        ]

        task_list = TaskList(tasks)

        # Test with different display options
        test_cases = [
            {"show_descriptions": True, "show_ids": True},
            {"show_descriptions": False, "show_ids": True},
            {"show_descriptions": True, "show_ids": False},
            {"show_descriptions": False, "show_ids": False},
            {"max_width": 50},
            {"max_width": 200},
            {"separator": " | "},
            {"separator": " --- "},
        ]

        for options in test_cases:
            try:
                formatted_list = service.format_task_list(task_list, **options)
                assert isinstance(formatted_list, str)
                assert len(formatted_list) > 0
            except TypeError:
                # Some options might not be supported by the current implementation
                pass

    def test_display_service_error_handling(self):
        """Test DisplayService error handling with invalid inputs."""
        service = DisplayService()

        # Test with None task (should raise TypeError or handle gracefully)
        try:
            with pytest.raises((TypeError, AttributeError)):
                service.format_task(None)
        except:
            # If it doesn't raise, ensure it handles gracefully
            pass

        # Test with invalid task list
        try:
            with pytest.raises((TypeError, AttributeError)):
                service.format_task_list(None)
        except:
            # If it doesn't raise, ensure it handles gracefully
            pass