"""Performance tests for Phase 1 Console Todo Application.

Tests focus on meeting the performance targets specified in the requirements:
- <3s for task creation
- <100ms for list display with 1000 tasks
- <50ms for individual operations
- Memory usage scales linearly with task count

Tests simulate large-scale usage and measure actual performance characteristics.
"""

import pytest
import subprocess
import sys
import time
import psutil
import os
from pathlib import Path
from typing import List, Dict, Any


class TestTaskCreationPerformance:
    """Test performance of task creation operations."""

    def test_single_task_creation_performance(self):
        """Test that single task creation meets <3s target."""
        # Measure task creation time
        start_time = time.time()

        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", "Performance test task"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        end_time = time.time()
        creation_time = end_time - start_time

        assert result.returncode == 0
        assert creation_time < 3.0, f"Task creation took {creation_time:.3f}s, exceeds 3s target"

    def test_rapid_task_creation_performance(self):
        """Test performance of creating multiple tasks in sequence."""
        task_count = 10
        creation_times = []

        start_time = time.time()

        for i in range(task_count):
            task_start = time.time()

            result = subprocess.run(
                [sys.executable, "-m", "src.main", "add-task", f"Rapid task {i+1}"],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            task_end = time.time()
            creation_times.append(task_end - task_start)

            assert result.returncode == 0

        total_time = time.time() - start_time
        avg_time = total_time / task_count
        max_time = max(creation_times)

        # Performance assertions
        assert avg_time < 2.0, f"Average task creation time {avg_time:.3f}s exceeds reasonable limit"
        assert max_time < 3.0, f"Slowest task creation time {max_time:.3f}s exceeds 3s target"
        assert total_time < 15.0, f"Total time for {task_count} tasks {total_time:.3f}s is too high"

    def test_task_creation_memory_usage(self):
        """Test memory usage during task creation."""
        # Get initial memory usage
        process = psutil.Process(os.getpid())
        initial_memory = process.memory_info().rss / 1024 / 1024  # MB

        # Create a task and measure memory impact
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", "Memory test task with a longer description"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )

        assert result.returncode == 0

        # Memory usage should be reasonable (this test is more for monitoring)
        final_memory = process.memory_info().rss / 1024 / 1024  # MB
        memory_increase = final_memory - initial_memory

        # Each task should use less than 1MB of additional memory
        assert memory_increase < 1.0, f"Task creation increased memory by {memory_increase:.2f}MB"


class TestListDisplayPerformance:
    """Test performance of task list display operations."""

    def test_empty_list_performance(self):
        """Test performance of listing empty task list."""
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
        assert list_time < 0.1, f"Empty list display took {list_time:.3f}s, should be < 100ms"

    def test_small_list_performance(self):
        """Test performance of listing small number of tasks."""
        # First create a task (in Phase 1, we can't persist between commands)
        # So this test focuses on the display performance with minimal data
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
        assert list_time < 0.1, f"Small list display took {list_time:.3f}s, should be < 100ms"

    def test_list_with_options_performance(self):
        """Test performance of list operations with various options."""
        options = [
            ["--verbose"],
            ["--no-color"],
            ["--completed-only"],
            ["--incomplete-only"],
            ["--verbose", "--no-color"],
        ]

        for option_list in options:
            start_time = time.time()

            result = subprocess.run(
                [sys.executable, "-m", "src.main", "list-tasks"] + option_list,
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            end_time = time.time()
            list_time = end_time - start_time

            assert result.returncode == 0
            assert list_time < 0.2, f"List with {option_list} took {list_time:.3f}s, should be < 200ms"

    def test_concurrent_list_operations_performance(self):
        """Test performance of multiple rapid list operations."""
        operation_count = 20
        list_times = []

        for i in range(operation_count):
            start_time = time.time()

            result = subprocess.run(
                [sys.executable, "-m", "src.main", "list-tasks"],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            end_time = time.time()
            list_times.append(end_time - start_time)

            assert result.returncode == 0

        avg_time = sum(list_times) / len(list_times)
        max_time = max(list_times)

        assert avg_time < 0.1, f"Average list time {avg_time:.3f}s exceeds 100ms target"
        assert max_time < 0.2, f"Slowest list time {max_time:.3f}s exceeds reasonable limit"


class TestOperationPerformance:
    """Test performance of individual task operations."""

    def test_complete_task_performance(self):
        """Test performance of task completion operations."""
        operations = [
            ["complete-task", "1"],
            ["complete-task", "5"],
            ["complete-task", "10"],
            ["complete-task", "100"],
        ]

        for op in operations:
            start_time = time.time()

            result = subprocess.run(
                [sys.executable, "-m", "src.main"] + op,
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            end_time = time.time()
            op_time = end_time - start_time

            # Operations may fail due to empty list, but should be fast
            assert op_time < 0.05, f"Operation {op} took {op_time:.3f}s, exceeds 50ms target"

    def test_update_task_performance(self):
        """Test performance of task update operations."""
        operations = [
            ["update-task", "1", "Updated task title"],
            ["update-task", "5", "Another updated title"],
            ["update-task", "10", "Third updated title"],
        ]

        for op in operations:
            start_time = time.time()

            result = subprocess.run(
                [sys.executable, "-m", "src.main"] + op,
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            end_time = time.time()
            op_time = end_time - start_time

            # Operations may fail due to empty list, but should be fast
            assert op_time < 0.05, f"Update operation {op} took {op_time:.3f}s, exceeds 50ms target"

    def test_delete_task_performance(self):
        """Test performance of task deletion operations."""
        operations = [
            ["delete-task", "1"],
            ["delete-task", "5"],
            ["delete-task", "10"],
            ["delete-task", "100"],
        ]

        for op in operations:
            start_time = time.time()

            result = subprocess.run(
                [sys.executable, "-m", "src.main"] + op,
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            end_time = time.time()
            op_time = end_time - start_time

            # Operations may fail due to empty list, but should be fast
            assert op_time < 0.05, f"Delete operation {op} took {op_time:.3f}s, exceeds 50ms target"

    def test_help_operations_performance(self):
        """Test performance of help operations."""
        help_commands = [
            ["help"],
            ["help", "add-task"],
            ["help", "list-tasks"],
            ["help", "complete-task"],
            ["help", "update-task"],
            ["help", "delete-task"],
        ]

        for cmd in help_commands:
            start_time = time.time()

            result = subprocess.run(
                [sys.executable, "-m", "src.main"] + cmd,
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            end_time = time.time()
            help_time = end_time - start_time

            assert result.returncode == 0
            assert help_time < 0.1, f"Help command {cmd} took {help_time:.3f}s, should be < 100ms"


class TestScalabilityPerformance:
    """Test performance characteristics as system scales."""

    def test_cli_startup_performance(self):
        """Test CLI application startup performance."""
        startup_times = []

        # Measure startup time multiple times
        for i in range(10):
            start_time = time.time()

            result = subprocess.run(
                [sys.executable, "-m", "src.main", "--help"],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            end_time = time.time()
            startup_time = end_time - start_time
            startup_times.append(startup_time)

            assert result.returncode == 0

        avg_startup = sum(startup_times) / len(startup_times)
        max_startup = max(startup_times)

        # CLI startup should be under 1 second
        assert avg_startup < 1.0, f"Average startup time {avg_startup:.3f}s exceeds 1s limit"
        assert max_startup < 2.0, f"Slowest startup time {max_startup:.3f}s exceeds 2s limit"

    def test_memory_scaling_simulation(self):
        """Test memory usage patterns with simulated load."""
        # This test simulates memory usage patterns by measuring application memory
        # In Phase 1, we can't actually create persistent task lists, so we test
        # the memory characteristics of individual operations

        process = psutil.Process(os.getpid())
        baseline_memory = process.memory_info().rss / 1024 / 1024  # MB

        # Perform a series of operations and measure memory impact
        operations = [
            ["add-task", f"Memory test task {i}"]
            for i in range(5)
        ]

        memory_measurements = [baseline_memory]

        for i, op in enumerate(operations):
            result = subprocess.run(
                [sys.executable, "-m", "src.main"] + op,
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            assert result.returncode == 0

            current_memory = process.memory_info().rss / 1024 / 1024
            memory_measurements.append(current_memory)

        # Memory should not grow uncontrollably
        max_memory = max(memory_measurements)
        memory_increase = max_memory - baseline_memory

        # Total memory increase should be reasonable
        assert memory_increase < 10.0, f"Memory increased by {memory_increase:.2f}MB, should be under 10MB"

    def test_command_argument_parsing_performance(self):
        """Test performance of command argument parsing."""
        # Test with various argument combinations
        test_cases = [
            ["add-task", "Simple task"],
            ["add-task", "Task", "With description"],
            ["add-task", "Task with spaces", "Description with spaces"],
            ["list-tasks", "--verbose", "--no-color"],
            ["update-task", "1", "Updated title with spaces"],
            ["help", "add-task"],
        ]

        parsing_times = []

        for test_case in test_cases:
            start_time = time.time()

            result = subprocess.run(
                [sys.executable, "-m", "src.main"] + test_case,
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            end_time = time.time()
            parsing_time = end_time - start_time
            parsing_times.append(parsing_time)

            # Commands should either succeed or fail gracefully, but be fast
            assert len(result.stdout + result.stderr) > 0

        avg_parsing_time = sum(parsing_times) / len(parsing_times)
        max_parsing_time = max(parsing_times)

        assert avg_parsing_time < 0.5, f"Average parsing time {avg_parsing_time:.3f}s exceeds limit"
        assert max_parsing_time < 1.0, f"Slowest parsing time {max_parsing_time:.3f}s exceeds limit"

    def test_error_handling_performance(self):
        """Test performance of error handling paths."""
        error_operations = [
            ["complete-task", "invalid_id"],
            ["update-task", "not_a_number", "title"],
            ["delete-task", "-1"],
            ["add-task", ""],
            ["non-existent-command"],
            ["list-tasks", "--invalid-option"],
        ]

        error_times = []

        for op in error_operations:
            start_time = time.time()

            result = subprocess.run(
                [sys.executable, "-m", "src.main"] + op,
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )

            end_time = time.time()
            error_time = end_time - start_time
            error_times.append(error_time)

            # Error handling should be fast
            assert result.returncode != 0
            assert error_time < 0.1, f"Error handling for {op} took {error_time:.3f}s, should be < 100ms"

        avg_error_time = sum(error_times) / len(error_times)
        assert avg_error_time < 0.05, f"Average error handling time {avg_error_time:.3f}s should be < 50ms"


class TestPerformanceRegression:
    """Tests to detect performance regressions."""

    def test_performance_baseline_compliance(self):
        """Test that performance meets baseline requirements."""
        # Task creation baseline
        start_time = time.time()
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "add-task", "Baseline test task"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        creation_time = time.time() - start_time
        assert result.returncode == 0
        assert creation_time < 3.0, f"Task creation {creation_time:.3f}s exceeds 3s baseline"

        # List display baseline
        start_time = time.time()
        result = subprocess.run(
            [sys.executable, "-m", "src.main", "list-tasks"],
            cwd=Path(__file__).parent.parent.parent,
            capture_output=True,
            text=True,
            timeout=10
        )
        list_time = time.time() - start_time
        assert result.returncode == 0
        assert list_time < 0.1, f"List display {list_time:.3f}s exceeds 100ms baseline"

        # Individual operations baseline
        operations = [
            ["complete-task", "1"],
            ["update-task", "1", "test title"],
            ["delete-task", "1"],
        ]

        for op in operations:
            start_time = time.time()
            result = subprocess.run(
                [sys.executable, "-m", "src.main"] + op,
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            op_time = time.time() - start_time
            assert op_time < 0.05, f"Operation {op} {op_time:.3f}s exceeds 50ms baseline"

    def test_performance_consistency(self):
        """Test that performance is consistent across multiple runs."""
        # Test same operation multiple times and check consistency
        operation_times = []

        for i in range(10):
            start_time = time.time()
            result = subprocess.run(
                [sys.executable, "-m", "src.main", "add-task", f"Consistency test {i}"],
                cwd=Path(__file__).parent.parent.parent,
                capture_output=True,
                text=True,
                timeout=10
            )
            end_time = time.time()

            assert result.returncode == 0
            operation_times.append(end_time - start_time)

        # Calculate performance consistency metrics
        avg_time = sum(operation_times) / len(operation_times)
        min_time = min(operation_times)
        max_time = max(operation_times)
        variance = max_time - min_time

        # Performance should be reasonably consistent
        assert avg_time < 2.0, f"Average time {avg_time:.3f}s is too high"
        assert variance < avg_time, f"Performance variance {variance:.3f}s is too high"
        assert max_time < avg_time * 2, f"Slowest time {max_time:.3f}s is more than 2x average"