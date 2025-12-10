"""Unit tests for the TaskList collection manager.

Tests follow TDD approach - these tests should FAIL before implementation,
then PASS after the TaskList class is properly implemented.
"""

import pytest
from src.models.task import Task
from src.models.task_list import TaskList
from src.lib.exceptions import TaskNotFoundError, ValidationError


class TestTaskListInitialization:
    """Test TaskList initialization and constructor."""

    def test_task_list_initialization_empty(self):
        """Test TaskList can be initialized without tasks."""
        task_list = TaskList()
        assert len(task_list) == 0
        assert task_list.get_all_tasks() == []
        assert task_list.next_id == 1

    def test_task_list_initialization_with_tasks(self):
        """Test TaskList can be initialized with existing tasks."""
        tasks = [
            Task(id=1, title="Task 1"),
            Task(id=2, title="Task 2", completed=True)
        ]
        task_list = TaskList(tasks)
        assert len(task_list) == 2
        assert task_list.next_id == 3  # Should be max_id + 1

    def test_task_list_initialization_with_unsorted_tasks(self):
        """Test TaskList handles unsorted input tasks."""
        tasks = [
            Task(id=3, title="Task 3"),
            Task(id=1, title="Task 1"),
            Task(id=2, title="Task 2")
        ]
        task_list = TaskList(tasks)
        assert len(task_list) == 3
        assert task_list.next_id == 4
        # Tasks should be accessible by ID regardless of input order

    def test_task_list_initialization_with_duplicate_ids(self):
        """Test TaskList handles duplicate IDs gracefully."""
        tasks = [
            Task(id=1, title="Task 1"),
            Task(id=1, title="Duplicate Task")
        ]
        # Should handle duplicates without crashing
        with pytest.raises(ValidationError):
            TaskList(tasks)


class TestTaskListTaskManagement:
    """Test TaskList task management methods."""

    def test_add_task_returns_correct_id(self):
        """Test add_task returns sequential ID starting from 1."""
        task_list = TaskList()

        first_id = task_list.add_task("First Task")
        assert first_id == 1

        second_id = task_list.add_task("Second Task")
        assert second_id == 2

        third_id = task_list.add_task("Third Task")
        assert third_id == 3

    def test_add_task_with_description(self):
        """Test add_task with optional description."""
        task_list = TaskList()

        task_id = task_list.add_task("Task with desc", "Description here")
        task = task_list.get_task(task_id)

        assert task.title == "Task with desc"
        assert task.description == "Description here"

    def test_add_task_increments_next_id(self):
        """Test that adding tasks increments next_id correctly."""
        task_list = TaskList()

        assert task_list.next_id == 1
        task_list.add_task("Task 1")
        assert task_list.next_id == 2
        task_list.add_task("Task 2")
        assert task_list.next_id == 3

    def test_add_task_stores_task_correctly(self):
        """Test that added tasks are stored correctly."""
        task_list = TaskList()

        task_id = task_list.add_task("Test Task", "Test Description")
        task = task_list.get_task(task_id)

        assert task.id == task_id
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is False

    def test_get_task_by_valid_id(self):
        """Test get_task returns correct task for valid ID."""
        task_list = TaskList()

        task_id = task_list.add_task("Test Task")
        retrieved_task = task_list.get_task(task_id)

        assert retrieved_task.id == task_id
        assert retrieved_task.title == "Test Task"

    def test_get_task_by_invalid_id(self):
        """Test get_task raises error for invalid ID."""
        task_list = TaskList()

        with pytest.raises(TaskNotFoundError):
            task_list.get_task(999)

        with pytest.raises(ValidationError):
            task_list.get_task(0)

        with pytest.raises(ValidationError):
            task_list.get_task(-1)

    def test_delete_existing_task(self):
        """Test delete_task removes existing task."""
        task_list = TaskList()

        task_id = task_list.add_task("Task to delete")
        assert len(task_list) == 1

        deleted_task = task_list.delete_task(task_id)
        assert len(task_list) == 0
        assert deleted_task.id == task_id
        assert deleted_task.title == "Task to delete"

    def test_delete_nonexistent_task(self):
        """Test delete_task raises error for nonexistent task."""
        task_list = TaskList()

        with pytest.raises(TaskNotFoundError):
            task_list.delete_task(999)

    def test_delete_task_preserves_other_tasks(self):
        """Test deleting a task doesn't affect other tasks."""
        task_list = TaskList()

        id1 = task_list.add_task("Task 1")
        id2 = task_list.add_task("Task 2")
        id3 = task_list.add_task("Task 3")

        task_list.delete_task(id2)

        assert len(task_list) == 2
        assert task_list.get_task(id1).title == "Task 1"
        assert task_list.get_task(id3).title == "Task 3"

        with pytest.raises(TaskNotFoundError):
            task_list.get_task(id2)

    def test_clear_all_tasks(self):
        """Test clear_all removes all tasks."""
        task_list = TaskList()

        task_list.add_task("Task 1")
        task_list.add_task("Task 2")
        task_list.add_task("Task 3")

        assert len(task_list) == 3

        task_list.clear_all()
        assert len(task_list) == 0
        assert task_list.get_all_tasks() == []
        assert task_list.next_id == 1  # Should reset to 1


class TestTaskListTaskStatusManagement:
    """Test TaskList task status management methods."""

    def test_complete_existing_task(self):
        """Test complete_task marks task as completed."""
        task_list = TaskList()

        task_id = task_list.add_task("Task to complete")
        assert task_list.get_task(task_id).completed is False

        task_list.complete_task(task_id)
        assert task_list.get_task(task_id).completed is True

    def test_complete_nonexistent_task(self):
        """Test complete_task raises error for nonexistent task."""
        task_list = TaskList()

        with pytest.raises(TaskNotFoundError):
            task_list.complete_task(999)

    def test_complete_already_completed_task(self):
        """Test completing already completed task doesn't cause error."""
        task_list = TaskList()

        task_id = task_list.add_task("Task")
        task_list.complete_task(task_id)

        # Should not raise error
        task_list.complete_task(task_id)
        assert task_list.get_task(task_id).completed is True

    def test_uncomplete_existing_task(self):
        """Test uncomplete_task marks task as incomplete."""
        task_list = TaskList()

        task_id = task_list.add_task("Task")
        task_list.complete_task(task_id)
        assert task_list.get_task(task_id).completed is True

        task_list.uncomplete_task(task_id)
        assert task_list.get_task(task_id).completed is False

    def test_uncomplete_nonexistent_task(self):
        """Test uncomplete_task raises error for nonexistent task."""
        task_list = TaskList()

        with pytest.raises(TaskNotFoundError):
            task_list.uncomplete_task(999)


class TestTaskListTaskUpdate:
    """Test TaskList task update methods."""

    def test_update_task_title(self):
        """Test update_task_title changes task title."""
        task_list = TaskList()

        task_id = task_list.add_task("Original Title")
        task_list.update_task_title(task_id, "New Title")

        task = task_list.get_task(task_id)
        assert task.title == "New Title"

    def test_update_task_title_nonexistent_task(self):
        """Test update_task_title raises error for nonexistent task."""
        task_list = TaskList()

        with pytest.raises(TaskNotFoundError):
            task_list.update_task_title(999, "New Title")

    def test_update_task_title_empty(self):
        """Test update_task_title raises error for empty title."""
        task_list = TaskList()

        task_id = task_list.add_task("Task")

        with pytest.raises(ValueError):
            task_list.update_task_title(task_id, "")

        with pytest.raises(ValueError):
            task_list.update_task_title(task_id, "   ")

    def test_update_task_description(self):
        """Test update_task_description changes task description."""
        task_list = TaskList()

        task_id = task_list.add_task("Task", "Original Description")
        task_list.update_task_description(task_id, "New Description")

        task = task_list.get_task(task_id)
        assert task.description == "New Description"

    def test_update_task_description_nonexistent_task(self):
        """Test update_task_description raises error for nonexistent task."""
        task_list = TaskList()

        with pytest.raises(TaskNotFoundError):
            task_list.update_task_description(999, "New Description")


class TestTaskListQueryMethods:
    """Test TaskList query and filtering methods."""

    def test_get_all_tasks(self):
        """Test get_all_tasks returns all tasks."""
        task_list = TaskList()

        assert task_list.get_all_tasks() == []

        task_list.add_task("Task 1")
        task_list.add_task("Task 2")
        task_list.add_task("Task 3")

        all_tasks = task_list.get_all_tasks()
        assert len(all_tasks) == 3

        titles = [task.title for task in all_tasks]
        assert "Task 1" in titles
        assert "Task 2" in titles
        assert "Task 3" in titles

    def test_get_all_tasks_sorted(self):
        """Test get_all_tasks returns tasks sorted by ID."""
        task_list = TaskList()

        # Add tasks - they will be assigned IDs sequentially (1, 2, 3)
        id1 = task_list.add_task("First")
        id2 = task_list.add_task("Second")
        id3 = task_list.add_task("Third")

        all_tasks = task_list.get_all_tasks()
        assert len(all_tasks) == 3
        assert all_tasks[0].id == id1  # Should be ID 1
        assert all_tasks[1].id == id2  # Should be ID 2
        assert all_tasks[2].id == id3  # Should be ID 3

    def test_get_completed_tasks(self):
        """Test get_completed_tasks returns only completed tasks."""
        task_list = TaskList()

        id1 = task_list.add_task("Task 1")
        id2 = task_list.add_task("Task 2")
        id3 = task_list.add_task("Task 3")

        task_list.complete_task(id1)
        task_list.complete_task(id3)

        completed = task_list.get_completed_tasks()
        assert len(completed) == 2

        completed_ids = [task.id for task in completed]
        assert id1 in completed_ids
        assert id3 in completed_ids
        assert id2 not in completed_ids

    def test_get_incomplete_tasks(self):
        """Test get_incomplete_tasks returns only incomplete tasks."""
        task_list = TaskList()

        id1 = task_list.add_task("Task 1")
        id2 = task_list.add_task("Task 2")
        id3 = task_list.add_task("Task 3")

        task_list.complete_task(id2)

        incomplete = task_list.get_incomplete_tasks()
        assert len(incomplete) == 2

        incomplete_ids = [task.id for task in incomplete]
        assert id1 in incomplete_ids
        assert id3 in incomplete_ids
        assert id2 not in incomplete_ids

    def test_task_count(self):
        """Test task_count returns correct number of tasks."""
        task_list = TaskList()

        assert task_list.task_count() == 0

        task_list.add_task("Task 1")
        assert task_list.task_count() == 1

        task_list.add_task("Task 2")
        assert task_list.task_count() == 2

        task_list.delete_task(1)
        assert task_list.task_count() == 1

    def test_completed_count(self):
        """Test completed_count returns correct number of completed tasks."""
        task_list = TaskList()

        assert task_list.completed_count() == 0

        id1 = task_list.add_task("Task 1")
        id2 = task_list.add_task("Task 2")
        id3 = task_list.add_task("Task 3")

        assert task_list.completed_count() == 0

        task_list.complete_task(id1)
        assert task_list.completed_count() == 1

        task_list.complete_task(id3)
        assert task_list.completed_count() == 2

    def test_incomplete_count(self):
        """Test incomplete_count returns correct number of incomplete tasks."""
        task_list = TaskList()

        assert task_list.incomplete_count() == 0

        id1 = task_list.add_task("Task 1")
        id2 = task_list.add_task("Task 2")
        id3 = task_list.add_task("Task 3")

        assert task_list.incomplete_count() == 3

        task_list.complete_task(id1)
        assert task_list.incomplete_count() == 2

        task_list.complete_task(id2)
        assert task_list.incomplete_count() == 1


class TestTaskListSpecialMethods:
    """Test TaskList special methods like __len__, __contains__, etc."""

    def test_len_method(self):
        """Test __len__ returns correct length."""
        task_list = TaskList()

        assert len(task_list) == 0

        task_list.add_task("Task 1")
        assert len(task_list) == 1

        task_list.add_task("Task 2")
        assert len(task_list) == 2

        task_list.delete_task(1)
        assert len(task_list) == 1

    def test_contains_method(self):
        """Test __contains__ checks if task ID exists."""
        task_list = TaskList()

        assert 1 not in task_list
        assert 999 not in task_list

        task_id = task_list.add_task("Test Task")
        assert task_id in task_list
        assert 1 in task_list
        assert 999 not in task_list

    def test_iteration(self):
        """Test TaskList can be iterated over."""
        task_list = TaskList()

        # Add some tasks
        task_list.add_task("Task 1")
        task_list.add_task("Task 2")
        task_list.add_task("Task 3")

        # Test iteration
        tasks_from_iteration = list(task_list)
        assert len(tasks_from_iteration) == 3

        # Should be sorted by ID
        for i, task in enumerate(tasks_from_iteration, 1):
            assert task.id == i

    def test_contains_task_object(self):
        """Test checking if Task object is in TaskList."""
        task_list = TaskList()

        task_id = task_list.add_task("Test Task")
        task = task_list.get_task(task_id)

        assert task in task_list

        # Task with same ID but different instance should be contained
        task_copy = Task(id=task_id, title="Different Title")
        assert task_copy in task_list

        # Task with different ID should not be contained
        different_task = Task(id=999, title="Test")
        assert different_task not in task_list


class TestTaskListEdgeCases:
    """Test TaskList edge cases and error conditions."""

    def test_add_task_validation(self):
        """Test add_task validates input parameters."""
        task_list = TaskList()

        # Empty title should raise error
        with pytest.raises(ValidationError):
            task_list.add_task("")

        with pytest.raises(ValidationError):
            task_list.add_task("   ")

        # Non-string title should raise error
        with pytest.raises(ValidationError):
            task_list.add_task(123)

        # Non-string description should raise error
        with pytest.raises(ValidationError):
            task_list.add_task("Valid Title", 123)

    def test_task_id_reuse_after_deletion(self):
        """Test that deleted task IDs are not reused."""
        task_list = TaskList()

        id1 = task_list.add_task("Task 1")
        id2 = task_list.add_task("Task 2")
        id3 = task_list.add_task("Task 3")

        # Delete middle task
        task_list.delete_task(id2)

        # Next task should get ID 4, not reuse deleted ID 2
        id4 = task_list.add_task("Task 4")
        assert id4 == 4
        assert task_list.next_id == 5

    def test_large_number_of_tasks(self):
        """Test TaskList handles large number of tasks efficiently."""
        task_list = TaskList()

        # Add many tasks
        for i in range(100):
            task_id = task_list.add_task(f"Task {i}")
            assert task_id == i + 1

        assert len(task_list) == 100
        assert task_list.next_id == 101

        # Test retrieval still works
        task_50 = task_list.get_task(50)
        assert task_50.title == "Task 49"

    def test_concurrent_modification_during_iteration(self):
        """Test iteration behavior when list is modified."""
        task_list = TaskList()

        # Add some tasks
        for i in range(5):
            task_list.add_task(f"Task {i}")

        # Start iteration
        iterator = iter(task_list)
        first_task = next(iterator)

        # Modify list during iteration
        task_list.add_task("New Task")

        # Should still be able to get remaining original tasks
        remaining_tasks = list(iterator)
        assert len(remaining_tasks) == 4  # Original 5 tasks minus first one

    def test_string_representation(self):
        """Test TaskList string representation."""
        task_list = TaskList()

        # Empty task list
        assert "0 tasks" in str(task_list).lower()

        # Non-empty task list
        task_list.add_task("Task 1")
        task_list.add_task("Task 2")
        task_list.complete_task(1)

        str_repr = str(task_list)
        assert "2" in str_repr
        assert "task" in str_repr.lower()