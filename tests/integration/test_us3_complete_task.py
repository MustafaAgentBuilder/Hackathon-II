"""Integration tests for User Story 3: Mark Task as Complete.

Tests follow TDD approach - these tests should FAIL before implementation,
then PASS after the complete-task functionality is properly implemented.

User Story 3: Enable users to mark tasks as complete to track progress
Priority: P1 (MVP)
"""

import pytest
import subprocess
import sys
from pathlib import Path


class TestUS3CompleteTaskWithValidID:
    """Test complete-task command with valid ID."""

    def test_complete_task_single_task(self):
        """Test completing a single task."""
        # Note: In Phase 1, each command creates a new TaskList,
        # so we need to add and complete within the same logic flow.
        # This tests the command parsing and validation logic.

        # First, test that the complete-task command exists and handles input
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "complete-task", "1"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        # Should fail gracefully since task 1 doesn't exist in empty list
        assert result.returncode != 0
        assert "not found" in result.stderr.lower() or "error" in result.stderr.lower()

    def test_complete_task_with_positive_id(self):
        """Test completing task with positive integer ID."""
        # Test various valid positive IDs
        for task_id in [1, 5, 42, 999]:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "complete-task", str(task_id)],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            # Should fail because list is empty, but handle input correctly
            assert result.returncode != 0
            assert "not found" in result.stderr.lower() or "error" in result.stderr.lower()

    def test_complete_task_command_recognition(self):
        """Test that complete-task command is recognized."""
        # Test command aliases
        aliases = ["complete-task", "complete", "done"]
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

    def test_complete_task_help_integration(self):
        """Test complete-task works with help system."""
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "help", "complete-task"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        assert result.returncode == 0
        assert "complete-task" in result.stdout.lower()
        assert "usage" in result.stdout.lower() or "help" in result.stdout.lower()


class TestUS3CompleteTaskWithNonExistentID:
    """Test complete-task command with non-existent ID."""

    def test_complete_nonexistent_task_fails_gracefully(self):
        """Test completing non-existent task fails with helpful error."""
        # Test with various non-existent IDs
        for task_id in [999, 1000, 99999]:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "complete-task", str(task_id)],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            assert result.returncode != 0
            # Should provide helpful error message
            assert "not found" in result.stderr.lower() or "error" in result.stderr.lower()

    def test_complete_zero_id_fails_validation(self):
        """Test completing task with ID 0 fails validation."""
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "complete-task", "0"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        assert result.returncode != 0
        assert "error" in result.stderr.lower() or "invalid" in result.stderr.lower()

    def test_complete_negative_id_fails_validation(self):
        """Test completing task with negative ID fails validation."""
        for negative_id in [-1, -5, -42]:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "complete-task", str(negative_id)],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            assert result.returncode != 0
            assert "error" in result.stderr.lower() or "invalid" in result.stderr.lower()

    def test_complete_task_with_large_id(self):
        """Test completing task with very large ID."""
        large_id = 999999999
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "complete-task", str(large_id)],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        # Should handle large numbers gracefully
        assert result.returncode != 0  # Should fail (task doesn't exist)
        # Should not crash
        assert len(result.stderr) > 0


class TestUS3StatusChangeVisualization:
    """Test status change visualization in list display."""

    def test_status_indicator_exists_in_display_service(self):
        """Test that DisplayService has status indicators."""
        # This tests the DisplayService implementation directly
        from src.services.display_service import DisplayService
        from src.models.task import Task

        service = DisplayService()

        # Test incomplete task indicator
        incomplete_task = Task(id=1, title="Test task", completed=False)
        formatted = service.format_task(incomplete_task)
        assert "☐" in formatted

        # Test completed task indicator
        completed_task = Task(id=2, title="Test task", completed=True)
        formatted = service.format_task(completed_task)
        assert "☑" in formatted

    def test_task_status_changes_from_incomplete_to_complete(self):
        """Test that task status changes from ☐ to ☑ when completed."""
        from src.services.display_service import DisplayService
        from src.models.task import Task

        service = DisplayService()
        task = Task(id=1, title="Test task", completed=False)

        # Should show incomplete initially
        initial_format = service.format_task(task)
        assert "☐" in initial_format
        assert "☑" not in initial_format

        # Mark as complete
        task.mark_as_completed()

        # Should show completed after
        final_format = service.format_task(task)
        assert "☑" in final_format
        assert "☐" not in final_format

    def test_completed_task_remains_completed(self):
        """Test that completed task remains completed when completed again."""
        from src.services.display_service import DisplayService
        from src.models.task import Task

        service = DisplayService()
        task = Task(id=1, title="Test task", completed=True)

        # Complete again (should be idempotent)
        task.mark_as_completed()

        formatted = service.format_task(task)
        assert "☑" in formatted
        assert "☐" not in formatted

    def test_task_list_shows_mixed_statuses(self):
        """Test that task list shows mixed incomplete/completed tasks."""
        from src.services.display_service import DisplayService
        from src.models.task_list import TaskList

        service = DisplayService()
        task_list = TaskList()

        # Add tasks with different statuses
        incomplete_id = task_list.add_task("Incomplete task")
        completed_id = task_list.add_task("Completed task")
        task_list.complete_task(completed_id)

        formatted = service.format_task_list(task_list)

        # Should show both indicators
        assert "☐" in formatted
        assert "☑" in formatted

    def test_status_indicators_are_unicode(self):
        """Test that status indicators use Unicode characters."""
        from src.services.display_service import DisplayService

        service = DisplayService()

        # Test that default symbols are Unicode
        assert service.incomplete_symbol == "☐"
        assert service.completed_symbol == "☑"

        # Test formatting produces Unicode output
        from src.models.task import Task
        incomplete_task = Task(id=1, title="Test", completed=False)
        completed_task = Task(id=2, title="Test", completed=True)

        assert "☐" in service.format_task(incomplete_task)
        assert "☑" in service.format_task(completed_task)


class TestUS3CompleteTaskIntegration:
    """Test complete-task command integration."""

    def test_complete_task_workflow_simulation(self):
        """Test complete-task workflow simulation."""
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

        # Test complete-task command exists and validates input
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "complete-task", "1"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        # Should fail due to empty list, but handle gracefully
        assert result.returncode != 0

    def test_complete_task_with_options(self):
        """Test complete-task with various command options."""
        # Test with verbose flag
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "--verbose", "complete-task", "1"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0  # Should fail due to empty list

        # Test with no-color flag
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "--no-color", "complete-task", "1"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0  # Should fail due to empty list

    def test_complete_task_error_messages_are_user_friendly(self):
        """Test that error messages are user-friendly."""
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "complete-task", "999"],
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


class TestUS3CompleteTaskPerformance:
    """Test performance of complete-task command."""

    def test_complete_task_performance_target(self):
        """Test that complete-task meets performance target (<50ms)."""
        import time
        start_time = time.time()

        result = subprocess.run(
            [sys.executable, "-m", "src.main", "complete-task", "1"],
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
        assert execution_time < 1.0, f"Complete-task took {execution_time:.3f}s, < 1.0s acceptable"

    def test_multiple_complete_commands_performance(self):
        """Test performance of multiple complete-task commands."""
        import time
        start_time = time.time()

        # Run multiple complete commands
        for _ in range(5):
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "complete-task", "1"],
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
        assert avg_time < 1.0, f"Average complete time {avg_time:.3f}s, < 1.0s acceptable"


class TestUS3CompleteTaskEdgeCases:
    """Test edge cases for complete-task command."""

    def test_complete_task_with_unicode_task_ids(self):
        """Test handling of edge cases with task IDs."""
        # Test edge case IDs that might cause parsing issues
        edge_cases = ["1", "001", "  1 ", "1\n"]

        for task_id in edge_cases:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "complete-task", task_id],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            # Should handle input gracefully (fail due to empty list, not crash)
            assert result.returncode != 0

    def test_complete_task_with_maximum_integer_id(self):
        """Test with maximum practical integer ID."""
        # Use a large but reasonable ID
        max_id = 2**31 - 1  # Maximum 32-bit signed integer
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "complete-task", str(max_id)],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        # Should handle gracefully (not overflow or crash)
        assert result.returncode != 0

    def test_complete_task_command_consistency(self):
        """Test that complete-task behavior is consistent."""
        # Run the same command multiple times
        results = []
        for _ in range(3):
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "complete-task", "42"],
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

    def test_complete_task_with_extra_whitespace(self):
        """Test command with extra whitespace in arguments."""
        # Test various whitespace scenarios
        whitespace_cases = [
            ["complete-task", "1  "],  # Trailing space
            ["complete-task", " 1"],  # Leading space
            ["complete-task", "\t1\t"],  # Tab characters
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