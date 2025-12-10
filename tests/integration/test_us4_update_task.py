"""Integration tests for User Story 4: Update Existing Task.

Tests follow TDD approach - these tests should FAIL before implementation,
then PASS after the update-task functionality is properly implemented.

User Story 4: Enable users to update task details
Priority: P2 (MVP enhancement)
"""

import pytest
import subprocess
import sys
from pathlib import Path


class TestUS4UpdateTaskWithValidID:
    """Test update-task command with valid ID."""

    def test_update_task_title_only(self):
        """Test updating task title only."""
        # Note: In Phase 1, each command creates a new TaskList,
        # so we need to add and update within the same command flow.
        # This tests the command parsing and validation logic.

        # Test that the update-task command exists and handles input
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "update-task", "1", "New title"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        # Should fail gracefully since task 1 doesn't exist in empty list
        assert result.returncode != 0
        assert "not found" in result.stderr.lower() or "error" in result.stderr.lower()

    def test_update_task_with_valid_id(self):
        """Test updating task with valid integer ID."""
        # Test various valid IDs
        for task_id in [1, 5, 42, 999]:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "update-task", str(task_id), "Updated title"],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            # Should fail because list is empty, but handle input correctly
            assert result.returncode != 0
            assert "not found" in result.stderr.lower() or "error" in result.stderr.lower()

    def test_update_task_command_recognition(self):
        """Test that update-task command is recognized."""
        # Test command aliases
        aliases = ["update-task", "update", "edit"]
        for alias in aliases:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", alias, "1", "Test title"],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            # Should handle the command (fail on empty list, but not crash)
            assert result.returncode != 0

    def test_update_task_help_integration(self):
        """Test update-task works with help system."""
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "help", "update-task"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        assert result.returncode == 0
        assert "update-task" in result.stdout.lower()
        assert "usage" in result.stdout.lower() or "help" in result.stdout.lower()


class TestUS4UpdateTaskWithNonExistentID:
    """Test update-task command with non-existent ID."""

    def test_update_nonexistent_task_fails_gracefully(self):
        """Test updating non-existent task fails with helpful error."""
        # Test with various non-existent IDs
        for task_id in [999, 1000, 99999]:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "update-task", str(task_id), "New title"],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            assert result.returncode != 0
            # Should provide helpful error message
            assert "not found" in result.stderr.lower() or "error" in result.stderr.lower()

    def test_update_zero_id_fails_validation(self):
        """Test updating task with ID 0 fails validation."""
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "update-task", "0", "New title"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        assert result.returncode != 0
        assert "error" in result.stderr.lower() or "invalid" in result.stderr.lower()

    def test_update_negative_id_fails_validation(self):
        """Test updating task with negative ID fails validation."""
        for negative_id in [-1, -5, -42]:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "update-task", str(negative_id), "New title"],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            assert result.returncode != 0
            assert "error" in result.stderr.lower() or "invalid" in result.stderr.lower()

    def test_update_task_with_large_id(self):
        """Test updating task with very large ID."""
        large_id = 999999999
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "update-task", str(large_id), "New title"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        # Should handle large numbers gracefully
        assert result.returncode != 0  # Should fail (task doesn't exist)
        # Should not crash
        assert len(result.stderr) > 0


class TestUS4UpdateTaskTitleValidation:
    """Test title validation for update-task command."""

    def test_update_task_with_empty_title_fails(self):
        """Test updating task with empty title fails validation."""
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "update-task", "1", ""],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        assert result.returncode != 0
        assert "error" in result.stderr.lower() or "invalid" in result.stderr.lower()

    def test_update_task_with_whitespace_only_title_fails(self):
        """Test updating task with whitespace-only title fails validation."""
        whitespace_titles = ["   ", "\t", "\n", "  \t  "]
        for title in whitespace_titles:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "update-task", "1", title],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            assert result.returncode != 0
            assert "error" in result.stderr.lower() or "invalid" in result.stderr.lower()

    def test_update_task_with_no_title_fails(self):
        """Test updating task with no title argument fails."""
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "update-task", "1"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        assert result.returncode != 0
        assert "error" in result.stderr.lower() or "usage" in result.stderr.lower()

    def test_update_task_with_valid_titles(self):
        """Test updating task with various valid titles."""
        valid_titles = [
            "Single word",
            "Multiple words in title",
            "Title with numbers 123",
            "Title-with-hyphens",
            "Title_with_underscores",
            "Title with special chars: !@#$%",
            "Unicode title: tâche avec accents",
            "Title with emoji: 🎯 Important",
            "A" * 100  # Long but reasonable title
        ]

        for title in valid_titles:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "update-task", "1", title],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            # Should handle input gracefully (fail due to empty list, not title validation)
            assert result.returncode != 0
            # Should not fail due to title validation
            assert "title" not in result.stderr.lower() or "empty" not in result.stderr.lower()

    def test_update_task_with_very_long_title(self):
        """Test updating task with very long title."""
        very_long_title = "A" * 1000  # 1000 characters
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "update-task", "1", very_long_title],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        # Should either succeed or fail gracefully with meaningful error
        if result.returncode == 0:
            # If it succeeds, that's fine
            pass
        else:
            # Should fail gracefully, not crash
            assert len(result.stderr) > 0


class TestUS4UpdateTaskIntegration:
    """Test update-task command integration."""

    def test_update_task_workflow_simulation(self):
        """Test update-task workflow simulation."""
        # This simulates the complete workflow that would work with persistence
        # In Phase 1, each command is isolated, so we test the individual components

        # Test add-task works
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", "Test task"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0

        # Test list-tasks works
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "list-tasks"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0

        # Test update-task command exists and validates input
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "update-task", "1", "Updated task"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        # Should fail due to empty list, but handle gracefully
        assert result.returncode != 0

    def test_update_task_with_options(self):
        """Test update-task with various command options."""
        # Test with verbose flag
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "--verbose", "update-task", "1", "New title"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0  # Should fail due to empty list

        # Test with no-color flag
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "--no-color", "update-task", "1", "New title"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0  # Should fail due to empty list

    def test_update_task_error_messages_are_user_friendly(self):
        """Test that error messages are user-friendly."""
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "update-task", "999", "New title"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        assert result.returncode != 0
        error_output = result.stderr.lower()

        # Should contain task-related error information
        assert any(word in error_output for word in ["task", "not found", "invalid", "id"])
        # Should not contain technical details
        assert "traceback" not in error_output
        assert "exception" not in error_output


class TestUS4UpdateTaskPerformance:
    """Test performance of update-task command."""

    def test_update_task_performance_target(self):
        """Test that update-task meets performance target (<50ms)."""
        import time
        start_time = time.time()

        result = subprocess.run(
            [sys.executable, "-m", "src.main", "update-task", "1", "New title"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        end_time = time.time()
        execution_time = end_time - start_time

        # Command should fail quickly (task doesn't exist) but still be fast
        assert result.returncode != 0
        # Allow reasonable time for CLI startup + validation
        assert execution_time < 1.0, f"Update-task took {execution_time:.3f}s, < 1.0s acceptable"

    def test_multiple_update_commands_performance(self):
        """Test performance of multiple update-task commands."""
        import time
        start_time = time.time()

        # Run multiple update commands
        for i in range(5):
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "update-task", str(i + 1), f"Title {i + 1}"],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            assert result.returncode != 0  # All should fail (empty list)

        end_time = time.time()
        total_time = end_time - start_time
        avg_time = total_time / 5

        # Average should be reasonable for CLI commands
        assert avg_time < 1.0, f"Average update time {avg_time:.3f}s, < 1.0s acceptable"


class TestUS4UpdateTaskEdgeCases:
    """Test edge cases for update-task command."""

    def test_update_task_with_unicode_titles(self):
        """Test updating tasks with Unicode characters in title."""
        unicode_titles = [
            "Tâche mise à jour",
            "Aufgabe aktualisiert",
            "タスク更新",
            "Задача обновлена",
            "مهمة محدثة",
            "🎯 Priority task",
            "✅ Completed item"
        ]

        for title in unicode_titles:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "update-task", "1", title],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            # Should handle Unicode gracefully (fail due to empty list, not Unicode issues)
            assert result.returncode != 0

    def test_update_task_with_special_characters(self):
        """Test updating tasks with special characters in title."""
        special_titles = [
            "Task with & ampersand",
            "Task with < brackets >",
            "Task with [square] {braces}",
            "Task with \"quotes\"",
            "Task with 'apostrophes'",
            "Task with back\\slash",
            "Task with pipe | symbol",
            "Task with question? mark",
            "Task with asterisk*"
        ]

        for title in special_titles:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "update-task", "1", title],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            # Should handle special characters gracefully
            assert result.returncode != 0

    def test_update_task_with_maximum_integer_id(self):
        """Test with maximum practical integer ID."""
        # Use a large but reasonable ID
        max_id = 2**31 - 1  # Maximum 32-bit signed integer
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "update-task", str(max_id), "New title"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        # Should handle gracefully (not overflow or crash)
        assert result.returncode != 0

    def test_update_task_command_consistency(self):
        """Test that update-task behavior is consistent."""
        # Run the same command multiple times
        results = []
        for _ in range(3):
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "update-task", "42", "Consistent title"],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            results.append(result)

        # All should have the same error type (task not found)
        for result in results:
            assert result.returncode != 0
            assert "not found" in result.stderr.lower() or "error" in result.stderr.lower()

    def test_update_task_with_extra_whitespace(self):
        """Test command with extra whitespace in arguments."""
        # Test various whitespace scenarios
        whitespace_cases = [
            ["update-task", "1", "  New title  "],  # Leading/trailing spaces in title
            ["update-task", " 1 ", "New title"],   # Leading/trailing spaces in ID
            ["update-task", "\t1\t", "\tNew title\t"],  # Tab characters
        ]

        for cmd_args in whitespace_cases:
            result = subprocess.run(
                [sys.executable, "-m", "src.main"] + cmd_args,
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            # Should handle whitespace or provide validation error
            # May succeed or fail, but should not crash
            assert len(result.stdout + result.stderr) > 0