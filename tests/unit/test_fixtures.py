"""Tests to verify that pytest fixtures are working correctly.

This test file validates that the conftest.py fixtures provide
proper test isolation and setup.
"""

import pytest


class TestFixtures:
    """Test that fixtures work correctly."""

    def test_temp_task_list_fixture(self, temp_task_list):
        """Test temp_task_list fixture provides isolated TaskList."""
        # Should have no tasks initially
        assert temp_task_list.task_count() == 0

        # Add a task
        task_id = temp_task_list.add_task("Test task")
        assert temp_task_list.task_count() == 1
        assert task_id == 1

    def test_sample_task_fixture(self, sample_task):
        """Test sample_task fixture provides correct sample data."""
        assert sample_task.id == 1
        assert sample_task.title == "Sample Task"
        assert sample_task.description == "Sample task description"
        assert sample_task.completed is False

    def test_completed_task_fixture(self, completed_task):
        """Test completed_task fixture provides completed task."""
        assert completed_task.id == 1
        assert completed_task.title == "Completed Task"
        assert completed_task.description == "This task is completed"
        assert completed_task.completed is True

    def test_multiple_tasks_fixture(self, multiple_tasks):
        """Test multiple_tasks fixture provides list of tasks."""
        assert len(multiple_tasks) == 3
        assert multiple_tasks[0].title == "Task 1"
        assert multiple_tasks[1].title == "Task 2"
        assert multiple_tasks[2].title == "Task 3"
        assert multiple_tasks[2].completed is True

    def test_empty_task_list_fixture(self, empty_task_list):
        """Test empty_task_list fixture provides truly empty TaskList."""
        assert empty_task_list.task_count() == 0
        assert len(empty_task_list.get_all_tasks()) == 0

    def test_populated_task_list_fixture(self, populated_task_list):
        """Test populated_task_list fixture provides tasks."""
        assert populated_task_list.task_count() == 3
        assert populated_task_list.completed_count() == 1
        assert populated_task_list.incomplete_count() == 2

    def test_command_parser_fixture(self, command_parser):
        """Test command_parser fixture provides working parser."""
        command = command_parser.parse(["add-task", "Test task"])
        assert command.action == "add-task"
        assert command.args["title"] == "Test task"

    def test_display_service_fixture(self, display_service):
        """Test display_service fixture provides working display service."""
        assert display_service.completed_symbol == "☑"
        assert display_service.incomplete_symbol == "☐"

    def test_todo_app_fixture(self, todo_app):
        """Test todo_app fixture provides working application."""
        assert todo_app.command_parser is not None
        assert todo_app.display_service is not None
        assert todo_app.task_list is not None

    def test_temp_directory_fixture(self, temp_directory):
        """Test temp_directory fixture provides temporary directory."""
        assert temp_directory.exists()
        assert temp_directory.is_dir()

    def test_fixture_isolation(self, temp_task_list, empty_task_list):
        """Test that fixtures provide isolated instances."""
        # Add task to temp_task_list
        temp_task_list.add_task("Task in temp_task_list")

        # empty_task_list should remain empty
        assert temp_task_list.task_count() == 1
        assert empty_task_list.task_count() == 0

    def test_fixture_independence(self, sample_task, temp_task_list):
        """Test that fixtures are independent of each other."""
        # sample_task should have id=1
        assert sample_task.id == 1

        # Adding to temp_task_list should also start with id=1
        task_id = temp_task_list.add_task("New task")
        assert task_id == 1

        # They are different objects
        assert sample_task is not temp_task_list.get_task(task_id)