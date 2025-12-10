"""CLI workflow tests for Phase 1 Console Todo Application.

These tests specifically focus on CLI interface workflows,
argument parsing, option handling, and user interaction patterns.
"""

import pytest
import subprocess
import sys
import time
from pathlib import Path
from typing import List, Dict, Any


class TestCLICommandWorkflows:
    """Test specific CLI command workflows and argument handling."""

    def test_add_task_argument_parsing_workflows(self):
        """Test various add-task argument parsing scenarios."""
        # Test with title only
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", "Simple task"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0
        assert "added" in result.stdout.lower()

        # Test with title and description
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", "Task with description", "This is the description"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0

        # Test with quoted title containing spaces
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", "Task with spaces in title"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0

        # Test with quoted description containing spaces
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", "Quoted desc", "Description with multiple words and spaces"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0

    def test_list_tasks_option_workflows(self):
        """Test list-tasks command with various options."""
        # Test basic list-tasks
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "list-tasks"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0

        # Test list-tasks with --completed-only
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "list-tasks", "--completed-only"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0

        # Test list-tasks with --incomplete-only
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "list-tasks", "--incomplete-only"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0

    def test_task_completion_workflows(self):
        """Test task completion workflows with different ID formats."""
        # Test complete-task with valid integer ID
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "complete-task", "1"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        # Should fail due to empty list, but command structure should be valid
        assert result.returncode != 0
        assert "not found" in result.stderr.lower()

        # Test complete-task with different valid IDs
        for task_id in [1, 5, 10, 42, 100]:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "complete-task", str(task_id)],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            assert result.returncode != 0  # Should fail due to empty list

        # Test complete-task with invalid ID formats
        invalid_ids = ["0", "-1", "abc", "1.5", "one"]
        for invalid_id in invalid_ids:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "complete-task", invalid_id],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            assert result.returncode != 0

    def test_task_update_workflows(self):
        """Test task update workflows."""
        # Test update-task with valid parameters
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "update-task", "1", "New task title"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0  # Should fail due to empty list

        # Test update-task with title containing spaces
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "update-task", "1", "Updated task title with spaces"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0  # Should fail due to empty list

        # Test update-task with special characters in title
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "update-task", "1", "Task with !@#$%^&*() characters"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0  # Should fail due to empty list

        # Test update-task with empty title (should fail validation)
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "update-task", "1", ""],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0

    def test_task_deletion_workflows(self):
        """Test task deletion workflows."""
        # Test delete-task with valid ID
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "delete-task", "1"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0  # Should fail due to empty list

        # Test delete-task with various valid IDs
        for task_id in [1, 5, 10, 42, 100]:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "delete-task", str(task_id)],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            assert result.returncode != 0  # Should fail due to empty list

        # Test delete-task with invalid IDs
        invalid_ids = ["0", "-1", "abc", "1.5", "one"]
        for invalid_id in invalid_ids:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "delete-task", invalid_id],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            assert result.returncode != 0


class TestCLIGlobalOptions:
    """Test global CLI options like --verbose, --no-color, --version."""

    def test_verbose_option_workflows(self):
        """Test --verbose option with various commands."""
        commands_with_verbose = [
            ["add-task", "Verbose test task"],
            ["list-tasks"],
            ["complete-task", "1"],
            ["update-task", "1", "Verbose update"],
            ["delete-task", "1"]
        ]

        for cmd_args in commands_with_verbose:
            # Test with --verbose flag
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "--verbose"] + cmd_args,
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            # Commands should handle --verbose flag appropriately
            assert len(result.stdout + result.stderr) > 0

    def test_no_color_option_workflows(self):
        """Test --no-color option with various commands."""
        commands_with_no_color = [
            ["add-task", "No color test task"],
            ["list-tasks"],
            ["help"]
        ]

        for cmd_args in commands_with_no_color:
            # Test with --no-color flag
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "--no-color"] + cmd_args,
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            assert result.returncode in [0, 1]  # Should not crash
            assert len(result.stdout + result.stderr) > 0

    def test_version_option_workflow(self):
        """Test --version option."""
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "--version"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0
        assert "1.0.0" in result.stdout or "todo" in result.stdout.lower()

    def test_combined_options_workflows(self):
        """Test combining multiple global options."""
        # Test combining --verbose and --no-color
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "--verbose", "--no-color", "list-tasks"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0
        assert len(result.stdout) > 0


class TestCLIHelpWorkflows:
    """Test help system workflows."""

    def test_general_help_workflows(self):
        """Test general help access methods."""
        help_commands = [
            ["help"],
            ["--help"],
            ["-h"]
        ]

        for help_cmd in help_commands:
            result = subprocess.run(
                [sys.executable, "-m", "src.main"] + help_cmd,
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            assert result.returncode == 0
            assert len(result.stdout) > 50  # Should have substantial help content

    def test_command_specific_help_workflows(self):
        """Test help for specific commands."""
        commands = [
            "add-task",
            "list-tasks",
            "complete-task",
            "update-task",
            "delete-task"
        ]

        for cmd in commands:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "help", cmd],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            assert result.returncode == 0
            assert cmd in result.stdout
            assert "usage" in result.stdout.lower() or "description" in result.stdout.lower()

    def test_help_with_invalid_command(self):
        """Test help with non-existent command."""
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "help", "non-existent-command"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0
        assert "unknown" in result.stderr.lower() or "not found" in result.stderr.lower()


class TestCLIErrorHandlingWorkflows:
    """Test CLI error handling workflows."""

    def test_invalid_command_error_workflows(self):
        """Test error handling for invalid commands."""
        invalid_commands = [
            ["invalid-command"],
            ["fake-command"],
            ["unknown-op"],
            [""],
            ["add"],  # Should be add-task
            ["list"],  # Should be list-tasks
        ]

        for cmd in invalid_commands:
            result = subprocess.run(
                [sys.executable, "-m", "src.main"] + cmd,
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            assert result.returncode != 0
            assert len(result.stderr) > 0

    def test_missing_arguments_error_workflows(self):
        """Test error handling for missing required arguments."""
        commands_missing_args = [
            ["add-task"],           # Missing title
            ["complete-task"],      # Missing task_id
            ["update-task"],        # Missing task_id and title
            ["update-task", "1"],   # Missing title
            ["delete-task"],        # Missing task_id
        ]

        for cmd in commands_missing_args:
            result = subprocess.run(
                [sys.executable, "-m", "src.main"] + cmd,
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            assert result.returncode != 0
            assert "error" in result.stderr.lower() or "usage" in result.stderr.lower()

    def test_excess_arguments_error_workflows(self):
        """Test error handling for too many arguments."""
        commands_with_excess_args = [
            ["complete-task", "1", "extra-arg"],
            ["delete-task", "1", "extra-arg"],
            ["list-tasks", "extra-arg"],
        ]

        for cmd in commands_with_excess_args:
            result = subprocess.run(
                [sys.executable, "-m", "src.main"] + cmd,
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            assert result.returncode != 0

    def test_argument_format_error_workflows(self):
        """Test error handling for incorrectly formatted arguments."""
        invalid_formats = [
            ["complete-task", "not-a-number"],
            ["complete-task", "1.5"],
            ["complete-task", "-1"],
            ["delete-task", "zero"],
            ["update-task", "abc", "title"],
            ["update-task", "-5", "title"],
        ]

        for cmd in invalid_formats:
            result = subprocess.run(
                [sys.executable, "-m", "src.main"] + cmd,
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            assert result.returncode != 0


class TestCLIInteractiveWorkflows:
    """Test workflows that might involve user interaction."""

    def test_no_arguments_default_behavior(self):
        """Test behavior when no arguments are provided."""
        result = subprocess.run(
            [sys.executable, "-m", "src.main"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        # Should default to help behavior
        assert result.returncode == 0
        assert len(result.stdout) > 20

    def test_keyboard_interrupt_handling(self):
        """Test graceful handling of keyboard interrupts."""
        # This test is more conceptual since we can't easily send SIGINT in subprocess
        # But we can verify the application doesn't crash unexpectedly
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", "Interrupt test"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        # Normal operation should work
        assert result.returncode == 0

    def test_long_running_command_handling(self):
        """Test handling of commands that might take longer to execute."""
        # Test with potentially long task titles and descriptions
        long_title = "A" * 150  # Long but within reasonable limits
        long_description = "B" * 500  # Long description

        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", long_title, long_description],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=15  # Give extra time for long operations
        )
        assert result.returncode == 0


class TestCLIOutputWorkflows:
    """Test CLI output formatting and content."""

    def test_output_consistency_workflows(self):
        """Test that command outputs are consistent and formatted correctly."""
        # Test success message formats
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", "Consistency test task"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0
        assert "task" in result.stdout.lower()
        assert "added" in result.stdout.lower()

        # Test that error messages go to stderr
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "complete-task", "invalid"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0
        assert len(result.stderr) > 0

    def test_verbose_output_content(self):
        """Test that verbose output contains additional information."""
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "--verbose", "add-task", "Verbose content test"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0
        assert len(result.stdout) > 20  # Should have more content than non-verbose

    def test_help_output_structure(self):
        """Test that help output is well-structured and readable."""
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "help"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0

        # Should contain key sections
        help_content = result.stdout.lower()
        assert any(keyword in help_content for keyword in ["command", "usage", "available", "help"])

        # Should be properly formatted with line breaks
        assert "\n" in result.stdout
        assert len(result.stdout.split("\n")) > 5  # Should have multiple lines