"""Unit tests for custom exception classes.

Tests follow TDD approach - these tests should FAIL before implementation,
then PASS after the exception classes are properly implemented.
"""

import pytest
from src.lib.exceptions import (
    TodoError,
    TaskNotFoundError,
    ValidationError,
    DuplicateTaskError,
    TaskAlreadyCompletedError,
    TaskNotCompletedError,
    InvalidCommandError,
    FileNotFoundError,
    PermissionError,
)


class TestTodoError:
    """Test the base TodoError exception class."""

    def test_todo_error_initialization(self):
        """Test TodoError can be initialized with a message."""
        error = TodoError("Test error message")
        assert error.message == "Test error message"

    def test_todo_error_inheritance(self):
        """Test TodoError inherits from Exception."""
        error = TodoError("Test message")
        assert isinstance(error, Exception)

    def test_todo_error_string_representation(self):
        """Test TodoError string representation returns the message."""
        error = TodoError("Test error message")
        assert str(error) == "Test error message"


class TestTaskNotFoundError:
    """Test the TaskNotFoundError exception class."""

    def test_task_not_found_error_initialization(self):
        """Test TaskNotFoundError can be initialized with task ID."""
        error = TaskNotFoundError(123)
        assert error.task_id == 123
        assert error.message == "Task with ID 123 not found"

    def test_task_not_found_error_inheritance(self):
        """Test TaskNotFoundError inherits from TodoError."""
        error = TaskNotFoundError(456)
        assert isinstance(error, TodoError)
        assert isinstance(error, Exception)

    def test_task_not_found_error_string_representation(self):
        """Test TaskNotFoundError string representation."""
        error = TaskNotFoundError(789)
        assert str(error) == "Task with ID 789 not found"


class TestValidationError:
    """Test the ValidationError exception class."""

    def test_validation_error_initialization(self):
        """Test ValidationError can be initialized with field, value, and reason."""
        error = ValidationError("title", "", "Title cannot be empty")
        assert error.field == "title"
        assert error.value == ""
        assert error.reason == "Title cannot be empty"
        assert error.message == "Invalid title: . Title cannot be empty"

    def test_validation_error_inheritance(self):
        """Test ValidationError inherits from TodoError."""
        error = ValidationError("description", "x" * 201, "Description too long")
        assert isinstance(error, TodoError)
        assert isinstance(error, Exception)

    def test_validation_error_string_representation(self):
        """Test ValidationError string representation."""
        error = ValidationError("id", "abc", "ID must be a number")
        assert str(error) == "Invalid id: abc. ID must be a number"


class TestDuplicateTaskError:
    """Test the DuplicateTaskError exception class."""

    def test_duplicate_task_error_initialization(self):
        """Test DuplicateTaskError can be initialized with title."""
        error = DuplicateTaskError("Buy groceries")
        assert error.title == "Buy groceries"
        assert error.message == "Task with title 'Buy groceries' already exists"

    def test_duplicate_task_error_inheritance(self):
        """Test DuplicateTaskError inherits from TodoError."""
        error = DuplicateTaskError("Test task")
        assert isinstance(error, TodoError)
        assert isinstance(error, Exception)

    def test_duplicate_task_error_string_representation(self):
        """Test DuplicateTaskError string representation."""
        error = DuplicateTaskError("Read book")
        assert str(error) == "Task with title 'Read book' already exists"


class TestTaskAlreadyCompletedError:
    """Test the TaskAlreadyCompletedError exception class."""

    def test_task_already_completed_error_initialization(self):
        """Test TaskAlreadyCompletedError can be initialized with task ID."""
        error = TaskAlreadyCompletedError(42)
        assert error.task_id == 42
        assert error.message == "Task 42 is already completed"

    def test_task_already_completed_error_inheritance(self):
        """Test TaskAlreadyCompletedError inherits from TodoError."""
        error = TaskAlreadyCompletedError(99)
        assert isinstance(error, TodoError)
        assert isinstance(error, Exception)

    def test_task_already_completed_error_string_representation(self):
        """Test TaskAlreadyCompletedError string representation."""
        error = TaskAlreadyCompletedError(1)
        assert str(error) == "Task 1 is already completed"


class TestTaskNotCompletedError:
    """Test the TaskNotCompletedError exception class."""

    def test_task_not_completed_error_initialization(self):
        """Test TaskNotCompletedError can be initialized with task ID."""
        error = TaskNotCompletedError(15)
        assert error.task_id == 15
        assert error.message == "Task 15 is not completed"

    def test_task_not_completed_error_inheritance(self):
        """Test TaskNotCompletedError inherits from TodoError."""
        error = TaskNotCompletedError(27)
        assert isinstance(error, TodoError)
        assert isinstance(error, Exception)

    def test_task_not_completed_error_string_representation(self):
        """Test TaskNotCompletedError string representation."""
        error = TaskNotCompletedError(3)
        assert str(error) == "Task 3 is not completed"


class TestInvalidCommandError:
    """Test the InvalidCommandError exception class."""

    def test_invalid_command_error_initialization(self):
        """Test InvalidCommandError can be initialized with command."""
        error = InvalidCommandError("invalid-cmd")
        assert error.command == "invalid-cmd"
        assert error.message == "Invalid command: invalid-cmd"

    def test_invalid_command_error_inheritance(self):
        """Test InvalidCommandError inherits from TodoError."""
        error = InvalidCommandError("bad-command")
        assert isinstance(error, TodoError)
        assert isinstance(error, Exception)

    def test_invalid_command_error_string_representation(self):
        """Test InvalidCommandError string representation."""
        error = InvalidCommandError("foo")
        assert str(error) == "Invalid command: foo"


class TestFileNotFoundError:
    """Test the FileNotFoundError exception class."""

    def test_file_not_found_error_initialization(self):
        """Test FileNotFoundError can be initialized with file path."""
        error = FileNotFoundError("/path/to/missing/file.txt")
        assert error.file_path == "/path/to/missing/file.txt"
        assert error.message == "File not found: /path/to/missing/file.txt"

    def test_file_not_found_error_inheritance(self):
        """Test FileNotFoundError inherits from TodoError."""
        error = FileNotFoundError("missing.json")
        assert isinstance(error, TodoError)
        assert isinstance(error, Exception)

    def test_file_not_found_error_string_representation(self):
        """Test FileNotFoundError string representation."""
        error = FileNotFoundError("data/tasks.json")
        assert str(error) == "File not found: data/tasks.json"


class TestPermissionError:
    """Test the PermissionError exception class."""

    def test_permission_error_initialization(self):
        """Test PermissionError can be initialized with operation."""
        error = PermissionError("write to system directory")
        assert error.operation == "write to system directory"
        assert error.message == "Insufficient permissions to write to system directory"

    def test_permission_error_inheritance(self):
        """Test PermissionError inherits from TodoError."""
        error = PermissionError("delete file")
        assert isinstance(error, TodoError)
        assert isinstance(error, Exception)

    def test_permission_error_string_representation(self):
        """Test PermissionError string representation."""
        error = PermissionError("read configuration")
        assert str(error) == "Insufficient permissions to read configuration"


class TestExceptionHierarchy:
    """Test the overall exception hierarchy and relationships."""

    def test_all_exceptions_inherit_from_todo_error(self):
        """Test all custom exceptions inherit from TodoError."""
        exceptions = [
            TaskNotFoundError(1),
            ValidationError("field", "value", "reason"),
            DuplicateTaskError("title"),
            TaskAlreadyCompletedError(1),
            TaskNotCompletedError(1),
            InvalidCommandError("cmd"),
            FileNotFoundError("path"),
            PermissionError("op"),
        ]

        for exception in exceptions:
            assert isinstance(exception, TodoError), f"{type(exception)} should inherit from TodoError"

    def test_all_exceptions_are_exception_instances(self):
        """Test all custom exceptions are instances of Exception."""
        exceptions = [
            TodoError("test"),
            TaskNotFoundError(1),
            ValidationError("field", "value", "reason"),
            DuplicateTaskError("title"),
            TaskAlreadyCompletedError(1),
            TaskNotCompletedError(1),
            InvalidCommandError("cmd"),
            FileNotFoundError("path"),
            PermissionError("op"),
        ]

        for exception in exceptions:
            assert isinstance(exception, Exception), f"{type(exception)} should be an Exception"

    def test_exception_raising_and_catching(self):
        """Test exceptions can be raised and caught properly."""
        # Test raising and catching TodoError
        with pytest.raises(TodoError) as exc_info:
            raise TodoError("Test error")
        assert str(exc_info.value) == "Test error"

        # Test raising and catching specific exceptions
        with pytest.raises(TaskNotFoundError) as exc_info:
            raise TaskNotFoundError(123)
        assert exc_info.value.task_id == 123

        with pytest.raises(ValidationError) as exc_info:
            raise ValidationError("title", "", "Empty title")
        assert exc_info.value.field == "title"
        assert exc_info.value.value == ""