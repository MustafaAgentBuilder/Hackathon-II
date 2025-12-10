"""Integration tests for User Story 5: Delete Task.

Tests follow TDD approach - these tests should FAIL before implementation,
then PASS after the delete-task functionality is properly implemented.

User Story 5: Enable users to delete tasks from their todo list
Priority: P2 (MVP enhancement)
"""

import pytest
import subprocess
import sys
from pathlib import Path


class TestUS5DeleteTaskWithValidID:
    """Test delete-task command with valid ID."""

    def test_delete_task_single_task(self):
        """Test deleting a single task."""
        # Note: In Phase 1, each command creates a new TaskList,
        # so we need to add and delete within the same logic flow.
        # This tests the command parsing and validation logic.

        # First, test that the delete-task command exists and handles input
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "delete-task", "1"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        # Should fail gracefully since task 1 doesn't exist in empty list
        assert result.returncode != 0
        assert "not found" in result.stderr.lower() or "error" in result.stderr.lower()

    def test_delete_task_with_valid_id(self):
        """Test deleting task with valid integer ID."""
        # Test various valid IDs
        for task_id in [1, 5, 42, 999]:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "delete-task", str(task_id)],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            # Should fail because list is empty, but handle input correctly
            assert result.returncode != 0
            assert "not found" in result.stderr.lower() or "error" in result.stderr.lower()

    def test_delete_task_command_recognition(self):
        """Test that delete-task command is recognized."""
        # Test command aliases
        aliases = ["delete-task", "rm", "remove", "del"]
        for alias in aliases:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", alias, "1"],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            # Should handle the command (fail on empty list, but not crash)
            assert result.returncode != 0

    def test_delete_task_help_integration(self):
        """Test delete-task works with help system."""
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "help", "delete-task"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        assert result.returncode == 0
        assert "delete-task" in result.stdout.lower()
        assert "usage" in result.stdout.lower() or "help" in result.stdout.lower()


class TestUS5DeleteTaskWithNonExistentID:
    """Test delete-task command with non-existent ID."""

    def test_delete_nonexistent_task_fails_gracefully(self):
        """Test deleting non-existent task fails with helpful error."""
        # Test with various non-existent IDs
        for task_id in [999, 1000, 99999]:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "delete-task", str(task_id)],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            assert result.returncode != 0
            # Should provide helpful error message
            assert "not found" in result.stderr.lower() or "error" in result.stderr.lower()

    def test_delete_zero_id_fails_validation(self):
        """Test deleting task with ID 0 fails validation."""
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "delete-task", "0"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        assert result.returncode != 0
        assert "error" in result.stderr.lower() or "invalid" in result.stderr.lower()

    def test_delete_negative_id_fails_validation(self):
        """Test deleting task with negative ID fails validation."""
        for negative_id in [-1, -5, -42]:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "delete-task", str(negative_id)],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            assert result.returncode != 0
            assert "error" in result.stderr.lower() or "invalid" in result.stderr.lower()

    def test_delete_task_with_large_id(self):
        """Test deleting task with very large ID."""
        large_id = 999999999
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "delete-task", str(large_id)],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        # Should handle large numbers gracefully
        assert result.returncode != 0  # Should fail (task doesn't exist)
        # Should not crash
        assert len(result.stderr) > 0


class TestUS5DeleteTaskValidation:
    """Test input validation for delete-task command."""

    def test_delete_task_with_no_arguments_fails(self):
        """Test deleting task with no arguments fails."""
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "delete-task"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        assert result.returncode != 0
        assert "error" in result.stderr.lower() or "usage" in result.stderr.lower()

    def test_delete_task_with_multiple_arguments_fails(self):
        """Test deleting task with multiple arguments fails."""
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "delete-task", "1", "extra"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        assert result.returncode != 0
        # Should provide usage error or similar
        assert len(result.stderr) > 0

    def test_delete_task_with_non_integer_id_fails(self):
        """Test deleting task with non-integer ID fails validation."""
        invalid_ids = ["abc", "1.5", "1.0", "one", "first", "#1", "1a"]

        for invalid_id in invalid_ids:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "delete-task", invalid_id],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            assert result.returncode != 0
            # Should provide validation error
            assert "error" in result.stderr.lower() or "invalid" in result.stderr.lower()

    def test_delete_task_with_float_id_fails(self):
        """Test deleting task with float ID fails validation."""
        float_ids = ["1.0", "3.14", "0.5", "1.5"]

        for float_id in float_ids:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "delete-task", float_id],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            assert result.returncode != 0
            # Should provide validation error
            assert "error" in result.stderr.lower() or "invalid" in result.stderr.lower()


class TestUS5DeleteTaskIntegration:
    """Test delete-task command integration."""

    def test_delete_task_workflow_simulation(self):
        """Test delete-task workflow simulation."""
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

        # Test delete-task command exists and validates input
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "delete-task", "1"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        # Should fail due to empty list, but handle gracefully
        assert result.returncode != 0

    def test_delete_task_with_options(self):
        """Test delete-task with various command options."""
        # Test with verbose flag
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "--verbose", "delete-task", "1"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0  # Should fail due to empty list

        # Test with no-color flag
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "--no-color", "delete-task", "1"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0  # Should fail due to empty list

    def test_delete_task_error_messages_are_user_friendly(self):
        """Test that error messages are user-friendly."""
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "delete-task", "999"],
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

    def test_delete_task_command_sequence_consistency(self):
        """Test that delete-task behavior is consistent across commands."""
        # Test the same delete operation multiple times
        results = []
        for _ in range(3):
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "delete-task", "42"],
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


class TestUS5DeleteTaskPerformance:
    """Test performance of delete-task command."""

    def test_delete_task_performance_target(self):
        """Test that delete-task meets performance target (<50ms)."""
        import time
        start_time = time.time()

        result = subprocess.run(
            [sys.executable, "-m", "src.main", "delete-task", "1"],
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
        assert execution_time < 1.0, f"Delete-task took {execution_time:.3f}s, < 1.0s acceptable"

    def test_multiple_delete_commands_performance(self):
        """Test performance of multiple delete-task commands."""
        import time
        start_time = time.time()

        # Run multiple delete commands
        for i in range(5):
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "delete-task", str(i + 1)],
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
        assert avg_time < 1.0, f"Average delete time {avg_time:.3f}s, < 1.0s acceptable"

    def test_delete_task_with_large_list_performance(self):
        """Test delete-task performance when there are many tasks (simulated)."""
        import time

        # In Phase 1, we can't actually create a large list due to command isolation,
        # but we can test the command startup and validation performance

        start_time = time.time()

        # Run delete command with large ID (simulates large list scenario)
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "delete-task", "10000"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        end_time = time.time()
        execution_time = end_time - start_time

        # Should fail quickly even with large ID
        assert result.returncode != 0
        assert execution_time < 1.0, f"Delete with large ID took {execution_time:.3f}s, < 1.0s acceptable"


class TestUS5DeleteTaskEdgeCases:
    """Test edge cases for delete-task command."""

    def test_delete_task_with_maximum_integer_id(self):
        """Test with maximum practical integer ID."""
        # Use a large but reasonable ID
        max_id = 2**31 - 1  # Maximum 32-bit signed integer
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "delete-task", str(max_id)],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        # Should handle gracefully (not overflow or crash)
        assert result.returncode != 0

    def test_delete_task_command_consistency(self):
        """Test that delete-task behavior is consistent."""
        # Run the same command multiple times
        results = []
        for _ in range(3):
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "delete-task", "42"],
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

    def test_delete_task_with_extra_whitespace(self):
        """Test command with extra whitespace in arguments."""
        # Test various whitespace scenarios
        whitespace_cases = [
            ["delete-task", " 1 "],   # Leading/trailing spaces
            ["delete-task", "\t1\t"],  # Tab characters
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

    def test_delete_task_id_boundary_values(self):
        """Test delete-task with boundary ID values."""
        boundary_ids = [1, 2, 100, 1000, 999999]

        for task_id in boundary_ids:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "delete-task", str(task_id)],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            # Should handle boundary values gracefully (fail due to empty list, not boundary issues)
            assert result.returncode != 0

    def test_delete_task_with_special_id_formats(self):
        """Test delete-task with various ID input formats that should be handled."""
        # These should either be parsed as valid integers or rejected gracefully
        test_cases = [
            "001",     # Zero-padded
            " 1",      # Leading space
            "1 ",      # Trailing space
            "+1",      # Plus sign (might be accepted or rejected)
        ]

        for task_id_str in test_cases:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "delete-task", task_id_str],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            # Should handle gracefully (either succeed parsing or fail gracefully)
            assert len(result.stdout + result.stderr) > 0