"""Unit tests for the CommandParser CLI argument parser.

Tests follow TDD approach - these tests should FAIL before implementation,
then PASS after the CommandParser class is properly implemented.
"""

import pytest
from src.services.command_parser import CommandParser, Command
from src.lib.exceptions import ValidationError, InvalidCommandError


class TestCommandParserInitialization:
    """Test CommandParser initialization."""

    def test_command_parser_initialization(self):
        """Test CommandParser can be initialized."""
        parser = CommandParser()
        assert parser is not None


class TestCommandParsing:
    """Test CommandParser command parsing functionality."""

    def test_parse_add_task_command(self):
        """Test parsing add-task command with title only."""
        parser = CommandParser()
        command = parser.parse(["add-task", "Buy groceries"])

        assert command.action == "add-task"
        assert command.args == {"title": "Buy groceries", "description": ""}

    def test_parse_add_task_command_with_description(self):
        """Test parsing add-task command with title and description."""
        parser = CommandParser()
        command = parser.parse(["add-task", "Buy groceries", "Get milk and eggs"])

        assert command.action == "add-task"
        assert command.args == {"title": "Buy groceries", "description": "Get milk and eggs"}

    def test_parse_list_tasks_command(self):
        """Test parsing list-tasks command."""
        parser = CommandParser()
        command = parser.parse(["list-tasks"])

        assert command.action == "list-tasks"
        assert command.args == {}

    def test_parse_complete_task_command(self):
        """Test parsing complete-task command."""
        parser = CommandParser()
        command = parser.parse(["complete-task", "42"])

        assert command.action == "complete-task"
        assert command.args == {"task_id": 42}

    def test_parse_update_task_command(self):
        """Test parsing update-task command."""
        parser = CommandParser()
        command = parser.parse(["update-task", "15", "Updated title"])

        assert command.action == "update-task"
        assert command.args == {"task_id": 15, "title": "Updated title"}

    def test_parse_delete_task_command(self):
        """Test parsing delete-task command."""
        parser = CommandParser()
        command = parser.parse(["delete-task", "7"])

        assert command.action == "delete-task"
        assert command.args == {"task_id": 7}

    def test_parse_help_command(self):
        """Test parsing help command."""
        parser = CommandParser()
        command = parser.parse(["help"])

        assert command.action == "help"
        assert command.args == {}

    def test_parse_empty_arguments(self):
        """Test parsing empty arguments returns help."""
        parser = CommandParser()
        command = parser.parse([])

        assert command.action == "help"
        assert command.args == {}

    def test_parse_unknown_command(self):
        """Test parsing unknown command raises error."""
        parser = CommandParser()

        with pytest.raises(InvalidCommandError):
            parser.parse(["unknown-command"])

    def test_parse_partial_command(self):
        """Test parsing incomplete command raises error."""
        parser = CommandParser()

        # Missing required arguments
        with pytest.raises(ValidationError):
            parser.parse(["add-task"])  # Missing title

        with pytest.raises(ValidationError):
            parser.parse(["complete-task"])  # Missing task ID

        with pytest.raises(ValidationError):
            parser.parse(["delete-task"])  # Missing task ID

        with pytest.raises(ValidationError):
            parser.parse(["update-task"])  # Missing task ID and title


class TestCommandValidation:
    """Test CommandParser argument validation."""

    def test_validate_task_id_format(self):
        """Test task ID validation accepts only positive integers."""
        parser = CommandParser()

        # Valid task IDs
        command = parser.parse(["complete-task", "1"])
        assert command.args["task_id"] == 1

        command = parser.parse(["complete-task", "999"])
        assert command.args["task_id"] == 999

        # Invalid task IDs
        with pytest.raises(ValidationError):
            parser.parse(["complete-task", "0"])

        with pytest.raises(ValidationError):
            parser.parse(["complete-task", "-1"])

        with pytest.raises(ValidationError):
            parser.parse(["complete-task", "abc"])

        with pytest.raises(ValidationError):
            parser.parse(["complete-task", "12.5"])

        with pytest.raises(ValidationError):
            parser.parse(["complete-task", "1e5"])

    def test_validate_task_title_not_empty(self):
        """Test task title validation prevents empty titles."""
        parser = CommandParser()

        # Valid titles
        parser.parse(["add-task", "Valid title"])
        parser.parse(["add-task", "A"])  # Single character
        parser.parse(["add-task", "Title with spaces"])

        # Invalid titles
        with pytest.raises(ValidationError):
            parser.parse(["add-task", ""])

        with pytest.raises(ValidationError):
            parser.parse(["add-task", "   "])  # Whitespace only

    def test_validate_update_task_arguments(self):
        """Test update-task command validation."""
        parser = CommandParser()

        # Valid update commands
        command = parser.parse(["update-task", "5", "New title"])
        assert command.args["task_id"] == 5
        assert command.args["title"] == "New title"

        # Missing arguments
        with pytest.raises(ValidationError):
            parser.parse(["update-task"])  # Missing task ID and title

        with pytest.raises(ValidationError):
            parser.parse(["update-task", "5"])  # Missing title

        # Invalid task ID
        with pytest.raises(ValidationError):
            parser.parse(["update-task", "abc", "Title"])

        # Empty title
        with pytest.raises(ValidationError):
            parser.parse(["update-task", "5", ""])


class TestCommandObject:
    """Test Command object functionality."""

    def test_command_object_creation(self):
        """Test Command object can be created."""
        command = Command("add-task", {"title": "Test", "description": ""})

        assert command.action == "add-task"
        assert command.args == {"title": "Test", "description": ""}

    def test_command_object_string_representation(self):
        """Test Command object string representation."""
        command = Command("list-tasks", {})
        str_repr = str(command)
        assert "list-tasks" in str_repr

    def test_command_object_equality(self):
        """Test Command object equality comparison."""
        cmd1 = Command("add-task", {"title": "Test"})
        cmd2 = Command("add-task", {"title": "Test"})
        cmd3 = Command("add-task", {"title": "Different"})

        assert cmd1 == cmd2
        assert cmd1 != cmd3

    def test_has_argument_method(self):
        """Test Command has_argument method."""
        command = Command("complete-task", {"task_id": 42})

        assert command.has_argument("task_id")
        assert not command.has_argument("title")
        assert not command.has_argument("nonexistent")

    def test_get_argument_method(self):
        """Test Command get_argument method."""
        command = Command("update-task", {"task_id": 15, "title": "New Title"})

        assert command.get_argument("task_id") == 15
        assert command.get_argument("title") == "New Title"

        # Test default value
        assert command.get_argument("description", "") == ""
        assert command.get_argument("nonexistent", "default") == "default"

        # Test without default (should raise error)
        with pytest.raises(KeyError):
            command.get_argument("nonexistent")


class TestCommandParserEdgeCases:
    """Test CommandParser edge cases and special scenarios."""

    def test_parse_quoted_arguments(self):
        """Test parsing arguments with quotes and spaces."""
        parser = CommandParser()

        # Title with spaces should work when provided as separate arguments
        command = parser.parse(["add-task", "Task", "with", "spaces"])
        assert command.args["title"] == "Task"
        # Additional arguments become description
        assert "with spaces" in command.args["description"]

    def test_parse_very_long_title(self):
        """Test parsing very long task titles."""
        parser = CommandParser()
        long_title = "A" * 200  # Very long title

        command = parser.parse(["add-task", long_title])
        assert command.args["title"] == long_title

    def test_parse_very_long_description(self):
        """Test parsing very long task descriptions."""
        parser = CommandParser()
        long_desc = "B" * 500  # Very long description

        command = parser.parse(["add-task", "Title", long_desc])
        assert command.args["description"] == long_desc

    def test_parse_unicode_arguments(self):
        """Test parsing arguments with Unicode characters."""
        parser = CommandParser()

        # Unicode title and description
        command = parser.parse([
            "add-task",
            "Tâche avec accents",
            "Déscription avec émojis 🎉"
        ])

        assert command.args["title"] == "Tâche avec accents"
        assert command.args["description"] == "Déscription avec émojis 🎉"

    def test_parse_special_characters(self):
        """Test parsing arguments with special characters."""
        parser = CommandParser()

        command = parser.parse([
            "add-task",
            "Task with symbols: !@#$%^&*()",
            "Description with <tags> & [brackets]"
        ])

        assert command.args["title"] == "Task with symbols: !@#$%^&*()"
        assert command.args["description"] == "Description with <tags> & [brackets]"

    def test_case_insensitive_command_names(self):
        """Test that command names can be case insensitive."""
        parser = CommandParser()

        # Test lowercase
        cmd1 = parser.parse(["list-tasks"])
        assert cmd1.action == "list-tasks"

        # Test mixed case
        cmd2 = parser.parse(["List-Tasks"])
        assert cmd2.action == "list-tasks"

        # Test uppercase
        cmd3 = parser.parse(["LIST-TASKS"])
        assert cmd3.action == "list-tasks"

    def test_command_aliases(self):
        """Test that command aliases work."""
        parser = CommandParser()

        # Test common aliases
        cmd1 = parser.parse(["ls"])  # Should alias to list-tasks
        assert cmd1.action == "list-tasks"

        cmd2 = parser.parse(["add", "Task title"])  # Should alias to add-task
        assert cmd2.action == "add-task"

        cmd3 = parser.parse(["rm", "1"])  # Should alias to delete-task
        assert cmd3.action == "delete-task"


class TestCommandParserHelp:
    """Test CommandParser help functionality."""

    def test_generate_help_text(self):
        """Test generating help text."""
        parser = CommandParser()
        help_text = parser.generate_help()

        assert "add-task" in help_text
        assert "list-tasks" in help_text
        assert "complete-task" in help_text
        assert "delete-task" in help_text
        assert "update-task" in help_text

    def test_generate_command_specific_help(self):
        """Test generating help for specific commands."""
        parser = CommandParser()

        add_help = parser.generate_command_help("add-task")
        assert "add-task" in add_help
        assert "title" in add_help.lower()

        complete_help = parser.generate_command_help("complete-task")
        assert "complete-task" in complete_help
        assert "task_id" in complete_help.lower()

    def test_help_for_unknown_command(self):
        """Test help for unknown command raises error."""
        parser = CommandParser()

        with pytest.raises(InvalidCommandError):
            parser.generate_command_help("unknown-command")


class TestCommandParserValidationRules:
    """Test CommandParser validation rules and business logic."""

    def test_task_title_length_validation(self):
        """Test task title length validation."""
        parser = CommandParser()

        # Reasonable length should work
        parser.parse(["add-task", "A" * 100])

        # Very long title should still work (let Task class handle validation)
        parser.parse(["add-task", "A" * 1000])

    def test_task_id_range_validation(self):
        """Test task ID range validation."""
        parser = CommandParser()

        # Small valid IDs
        parser.parse(["complete-task", "1"])
        parser.parse(["complete-task", "2"])

        # Larger valid IDs
        parser.parse(["complete-task", "999999"])

        # IDs that are technically valid but might be unreasonable
        parser.parse(["complete-task", "1000000"])

    def test_multiple_arguments_handling(self):
        """Test handling multiple arguments in description."""
        parser = CommandParser()

        # Multiple arguments should be concatenated into description
        command = parser.parse([
            "add-task",
            "Main title",
            "First part of description",
            "Second part",
            "Third part"
        ])

        assert command.args["title"] == "Main title"
        assert "First part of description" in command.args["description"]
        assert "Second part" in command.args["description"]
        assert "Third part" in command.args["description"]

    def test_parse_command_with_flags(self):
        """Test parsing commands with optional flags."""
        parser = CommandParser()

        # Test with verbose flag (if implemented)
        try:
            command = parser.parse(["list-tasks", "--verbose"])
            # If verbose flag is implemented, this should work
            assert command.action == "list-tasks"
        except (InvalidCommandError, ValidationError):
            # If not implemented, this is acceptable
            pass

    def test_parse_command_with_short_flags(self):
        """Test parsing commands with short flags."""
        parser = CommandParser()

        # Test with short flag (if implemented)
        try:
            command = parser.parse(["list-tasks", "-v"])
            # If short verbose flag is implemented, this should work
            assert command.action == "list-tasks"
        except (InvalidCommandError, ValidationError):
            # If not implemented, this is acceptable
            pass