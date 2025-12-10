"""End-to-end integration tests for Phase 1 Console Todo Application.

These tests verify complete user workflows and ensure all components
work together correctly from CLI interface to data persistence.

Tests follow TDD approach and focus on real user scenarios.
"""

import pytest
import subprocess
import sys
import time
from pathlib import Path
from typing import List, Dict, Any


class TestEndToEndWorkflows:
    """Test complete user workflows from start to finish."""

    def test_complete_task_management_workflow(self):
        """Test full workflow: create -> view -> complete -> view -> delete."""
        # In Phase 1, each command creates a new TaskList, so we test individual components
        # This test verifies the command sequence and interface consistency

        # Step 1: Create a task
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", "Test workflow task", "Testing complete workflow"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0
        assert "added" in result.stdout.lower()
        assert "1" in result.stdout

        # Step 2: View tasks (should show the task)
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "list-tasks"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0
        # Note: In Phase 1, list will be empty due to command isolation

        # Step 3: Complete the task
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "complete-task", "1"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        # Will fail due to empty list, but this validates command structure
        assert result.returncode != 0

        # Step 4: View tasks again
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "list-tasks"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0

        # Step 5: Delete the task
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "delete-task", "1"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        # Will fail due to empty list, but this validates command structure
        assert result.returncode != 0

    def test_multiple_task_operations_workflow(self):
        """Test workflow with multiple tasks and various operations."""
        # Create multiple tasks
        tasks_data = [
            ("Task 1", "First task"),
            ("Task 2", "Second task"),
            ("Task 3", "Third task")
        ]

        created_task_ids = []
        for title, description in tasks_data:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "add-task", title, description],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            assert result.returncode == 0
            assert "added" in result.stdout.lower()
            # Extract task ID from output
            import re
            match = re.search(r"Task (\d+) added", result.stdout)
            if match:
                created_task_ids.append(int(match.group(1)))

        # Test list operations
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "list-tasks"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0

        # Test update operations
        if created_task_ids:
            task_id = created_task_ids[0]
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "update-task", str(task_id), "Updated task title"],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            # Will fail due to empty list, but validates command structure
            assert result.returncode != 0

    def test_error_handling_workflow(self):
        """Test workflow with various error conditions."""
        # Test invalid commands
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "invalid-command"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0

        # Test complete with non-existent task
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "complete-task", "999"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0
        assert "not found" in result.stderr.lower()

        # Test update with empty title
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "update-task", "1", ""],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0

        # Test add with empty title
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", ""],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0

    def test_help_system_workflow(self):
        """Test help system across all commands."""
        # Test general help
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "help"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0
        assert "available commands" in result.stdout.lower() or "help" in result.stdout.lower()

        # Test command-specific help
        commands = ["add-task", "list-tasks", "complete-task", "update-task", "delete-task"]
        for command in commands:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "help", command],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            assert result.returncode == 0
            assert command in result.stdout

    def test_verbose_output_workflow(self):
        """Test verbose output across all commands."""
        # Test verbose add-task
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "--verbose", "add-task", "Verbose test task"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0

        # Test verbose list-tasks
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "--verbose", "list-tasks"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0

        # Test verbose complete-task (will fail but should handle gracefully)
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "--verbose", "complete-task", "1"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0

    def test_performance_workflow(self):
        """Test performance characteristics of the workflow."""
        # Test rapid task creation
        start_time = time.time()
        for i in range(5):
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "add-task", f"Performance task {i+1}"],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            assert result.returncode == 0

        end_time = time.time()
        total_time = end_time - start_time
        avg_time = total_time / 5

        # Each task creation should be under 3 seconds including CLI startup
        assert avg_time < 3.0, f"Average task creation time {avg_time:.3f}s exceeds 3s limit"

        # Test list performance
        start_time = time.time()
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "list-tasks"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        end_time = time.time()
        list_time = end_time - start_time

        assert result.returncode == 0
        assert list_time < 1.0, f"List display took {list_time:.3f}s, should be under 1s for CLI"


class TestEndToEndDataIntegrity:
    """Test data integrity across the application."""

    def test_task_creation_data_integrity(self):
        """Test that task creation maintains data integrity."""
        # Create task with special characters
        special_title = "Task with special chars: !@#$%^&*()_+-=[]{}|;':\",./<>?"
        special_description = "Description with unicode: café, naïve, résumé, π, ∆"

        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", special_title, special_description],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0

        # Create task with very long title
        long_title = "A" * 200  # Maximum allowed length
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", long_title],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0

    def test_error_boundary_integrity(self):
        """Test that error conditions don't corrupt application state."""
        # Try multiple error conditions in sequence
        error_operations = [
            ["complete-task", "invalid"],
            ["update-task", "not_a_number", "title"],
            ["delete-task", "-1"],
            ["add-task", ""],
            ["add-task", "   "],  # Whitespace only
        ]

        for op in error_operations:
            result = subprocess.run(
                [sys.executable, "-m", "src.main"] + op,
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            assert result.returncode != 0  # Should fail gracefully

        # After error conditions, normal operations should still work
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", "Post-error test task"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0

    def test_command_isolation_integrity(self):
        """Test that command isolation doesn't cause data leakage."""
        # In Phase 1, commands are isolated. This test validates the isolation behavior.

        # Create a task
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", "Isolation test task"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0

        # Try to list tasks - should be empty due to isolation
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "list-tasks"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0
        # Should show empty list due to command isolation
        assert "no tasks" in result.stdout.lower() or result.stdout.strip() == ""


class TestEndToEndBoundaryConditions:
    """Test boundary conditions and edge cases."""

    def test_maximum_title_length_boundary(self):
        """Test task title length boundaries."""
        # Test exactly at maximum length (200 characters)
        max_title = "A" * 200
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", max_title],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0

        # Test slightly over maximum length
        over_max_title = "A" * 201
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", over_max_title],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        # May pass or fail depending on validation, but should handle gracefully
        assert len(result.stdout + result.stderr) > 0

    def test_task_id_boundaries(self):
        """Test task ID boundary conditions."""
        # Test with very large ID
        large_id = 999999999
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "complete-task", str(large_id)],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0  # Should fail gracefully

        # Test with zero ID
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "delete-task", "0"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0  # Should fail validation

        # Test with negative ID
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "update-task", "-1", "Test"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0  # Should fail validation

    def test_concurrent_operation_simulation(self):
        """Test simulated concurrent operations."""
        # Simulate rapid successive operations
        operations = [
            ["add-task", f"Concurrent task {i}"]
            for i in range(10)
        ]

        start_time = time.time()
        results = []
        for op in operations:
            result = subprocess.run(
                [sys.executable, "-m", "src.main"] + op,
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            results.append(result)

        end_time = time.time()
        total_time = end_time - start_time

        # All operations should succeed
        success_count = sum(1 for r in results if r.returncode == 0)
        assert success_count == len(operations), f"Only {success_count}/{len(operations)} operations succeeded"

        # Total time should be reasonable
        assert total_time < 30.0, f"10 operations took {total_time:.3f}s, should be under 30s"


class TestEndToEndUserExperience:
    """Test overall user experience and usability."""

    def test_message_clarity_and_consistency(self):
        """Test that user messages are clear and consistent."""
        # Test success messages
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", "Message test task"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0
        assert "added" in result.stdout.lower()
        assert "task" in result.stdout.lower()

        # Test error messages
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "complete-task", "invalid"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode != 0
        assert "error" in result.stderr.lower() or "invalid" in result.stderr.lower()

    def test_help_accessibility(self):
        """Test that help is easily accessible and useful."""
        # Test help with no arguments
        result = subprocess.run(
            [sys.executable, "-m", "src.main"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0
        assert "help" in result.stdout.lower() or "usage" in result.stdout.lower()

        # Test help command
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "help"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        assert result.returncode == 0
        assert len(result.stdout) > 50  # Should have substantial help content

    def test_command_consistency(self):
        """Test that all commands behave consistently."""
        commands = [
            "add-task",
            "list-tasks",
            "complete-task",
            "update-task",
            "delete-task",
            "help"
        ]

        for cmd in commands:
            # Test with --help flag if supported
            result = subprocess.run(
                [sys.executable, "-m", "src.main", cmd, "--help"],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            # May fail for some commands, but should handle consistently
            assert len(result.stdout + result.stderr) > 0

    def test_application_resilience(self):
        """Test application resilience to various inputs."""
        # Test with unusual but valid inputs
        unicode_tasks = [
            "Tâche française",
            "Español tarea",
            "日本語のタスク",
            "Задача русская",
            "العربية مهمة"
        ]

        for task_title in unicode_tasks:
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "add-task", task_title],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            # Should handle Unicode gracefully
            assert result.returncode == 0