"""TaskService module for business logic operations.

This module defines the TaskService class which handles business logic
for task operations, providing a layer between the CLI interface and
the data models.
"""

from typing import List, Optional
from src.models.task import Task
from src.models.task_list import TaskList
from src.lib.exceptions import ValidationError, TaskNotFoundError, TodoError


class TaskService:
    """Service layer for task business logic operations.

    This class provides high-level task operations with validation,
    business rules, and error handling.
    """

    def __init__(self, task_list: Optional[TaskList] = None):
        """Initialize a new TaskService.

        Args:
            task_list: Optional TaskList instance (creates new one if None)
        """
        self.task_list = task_list if task_list is not None else TaskList()

    def add_task(self, title: str, description: str = "") -> int:
        """Add a new task with validation.

        Args:
            title: Task title (required, non-empty)
            description: Task description (optional)

        Returns:
            ID of the newly created task

        Raises:
            ValidationError: If title is invalid
            TodoError: If task creation fails
        """
        # Validate title
        if not title:
            raise ValidationError("title", "", "Title cannot be empty")

        if not isinstance(title, str):
            raise ValidationError("title", str(type(title)), "Title must be a string")

        title = title.strip()
        if not title:
            raise ValidationError("title", "", "Title cannot be empty or whitespace only")

        # Validate description
        if description is None:
            description = ""
        elif not isinstance(description, str):
            raise ValidationError("description", str(type(description)), "Description must be a string")

        # Create the task
        try:
            task_id = self.task_list.add_task(title, description)
            return task_id
        except Exception as e:
            raise TodoError(f"Failed to create task: {e}")

    def complete_task(self, task_id: int) -> None:
        """Mark a task as completed.

        Args:
            task_id: ID of the task to complete

        Raises:
            ValidationError: If task_id is invalid
            TaskNotFoundError: If task doesn't exist
            TodoError: If completion fails
        """
        # Validate task_id
        if not isinstance(task_id, int):
            raise ValidationError("task_id", str(type(task_id)), "Task ID must be an integer")

        if task_id <= 0:
            raise ValidationError("task_id", str(task_id), "Task ID must be a positive integer")

        # Complete the task
        try:
            self.task_list.complete_task(task_id)
        except TaskNotFoundError:
            raise
        except Exception as e:
            raise TodoError(f"Failed to complete task {task_id}: {e}")

    def uncomplete_task(self, task_id: int) -> None:
        """Mark a task as incomplete.

        Args:
            task_id: ID of the task to mark as incomplete

        Raises:
            ValidationError: If task_id is invalid
            TaskNotFoundError: If task doesn't exist
            TodoError: If operation fails
        """
        # Validate task_id
        if not isinstance(task_id, int):
            raise ValidationError("task_id", str(type(task_id)), "Task ID must be an integer")

        if task_id <= 0:
            raise ValidationError("task_id", str(task_id), "Task ID must be a positive integer")

        # Mark task as incomplete
        try:
            self.task_list.uncomplete_task(task_id)
        except TaskNotFoundError:
            raise
        except Exception as e:
            raise TodoError(f"Failed to mark task {task_id} as incomplete: {e}")

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> None:
        """Update an existing task.

        Args:
            task_id: ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Raises:
            ValidationError: If parameters are invalid
            TaskNotFoundError: If task doesn't exist
            TodoError: If update fails
        """
        # Validate task_id
        if not isinstance(task_id, int):
            raise ValidationError("task_id", str(type(task_id)), "Task ID must be an integer")

        if task_id <= 0:
            raise ValidationError("task_id", str(task_id), "Task ID must be a positive integer")

        # At least one field must be provided
        if title is None and description is None:
            raise ValidationError("parameters", "none", "At least title or description must be provided")

        # Validate title if provided
        if title is not None:
            if not isinstance(title, str):
                raise ValidationError("title", str(type(title)), "Title must be a string")

            title = title.strip()
            if not title:
                raise ValidationError("title", "", "Title cannot be empty or whitespace only")

        # Validate description if provided
        if description is not None and not isinstance(description, str):
            raise ValidationError("description", str(type(description)), "Description must be a string")

        # Update the task
        try:
            if title is not None:
                self.task_list.update_task_title(task_id, title)
            if description is not None:
                self.task_list.update_task_description(task_id, description)
        except TaskNotFoundError:
            raise
        except Exception as e:
            raise TodoError(f"Failed to update task {task_id}: {e}")

    def delete_task(self, task_id: int) -> Task:
        """Delete a task.

        Args:
            task_id: ID of the task to delete

        Returns:
            The deleted task

        Raises:
            ValidationError: If task_id is invalid
            TaskNotFoundError: If task doesn't exist
            TodoError: If deletion fails
        """
        # Validate task_id
        if not isinstance(task_id, int):
            raise ValidationError("task_id", str(type(task_id)), "Task ID must be an integer")

        if task_id <= 0:
            raise ValidationError("task_id", str(task_id), "Task ID must be a positive integer")

        # Get the task before deletion (for return value)
        task = self.get_task(task_id)

        # Delete the task
        try:
            self.task_list.delete_task(task_id)
            return task
        except TaskNotFoundError:
            raise
        except Exception as e:
            raise TodoError(f"Failed to delete task {task_id}: {e}")

    def get_task(self, task_id: int) -> Task:
        """Get a task by ID.

        Args:
            task_id: ID of the task to retrieve

        Returns:
            The task with the specified ID

        Raises:
            ValidationError: If task_id is invalid
            TaskNotFoundError: If task doesn't exist
        """
        # Validate task_id
        if not isinstance(task_id, int):
            raise ValidationError("task_id", str(type(task_id)), "Task ID must be an integer")

        if task_id <= 0:
            raise ValidationError("task_id", str(task_id), "Task ID must be a positive integer")

        # Get the task
        try:
            return self.task_list.get_task(task_id)
        except TaskNotFoundError:
            raise

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks.

        Returns:
            List of all tasks
        """
        return self.task_list.get_all_tasks()

    def get_completed_tasks(self) -> List[Task]:
        """Get all completed tasks.

        Returns:
            List of completed tasks
        """
        return self.task_list.get_completed_tasks()

    def get_incomplete_tasks(self) -> List[Task]:
        """Get all incomplete tasks.

        Returns:
            List of incomplete tasks
        """
        return self.task_list.get_incomplete_tasks()

    def get_task_count(self) -> int:
        """Get total number of tasks.

        Returns:
            Total task count
        """
        return self.task_list.task_count()

    def get_completed_count(self) -> int:
        """Get number of completed tasks.

        Returns:
            Completed task count
        """
        return self.task_list.completed_count()

    def get_incomplete_count(self) -> int:
        """Get number of incomplete tasks.

        Returns:
            Incomplete task count
        """
        return self.task_list.incomplete_count()

    def clear_all_tasks(self) -> None:
        """Clear all tasks.

        This removes all tasks from the service.
        """
        self.task_list.clear_all()

    def task_exists(self, task_id: int) -> bool:
        """Check if a task exists.

        Args:
            task_id: ID of the task to check

        Returns:
            True if task exists, False otherwise
        """
        try:
            self.task_list.get_task(task_id)
            return True
        except TaskNotFoundError:
            return False

    def search_tasks(self, query: str) -> List[Task]:
        """Search for tasks by title or description.

        Args:
            query: Search query string

        Returns:
            List of tasks matching the query

        Raises:
            ValidationError: If query is invalid
        """
        # Validate query
        if not isinstance(query, str):
            raise ValidationError("query", str(type(query)), "Query must be a string")

        query = query.strip().lower()
        if not query:
            raise ValidationError("query", "", "Query cannot be empty")

        # Search tasks
        matching_tasks = []
        for task in self.get_all_tasks():
            if (query in task.title.lower() or
                (task.description and query in task.description.lower())):
                matching_tasks.append(task)

        return matching_tasks

    def get_task_statistics(self) -> dict:
        """Get task statistics.

        Returns:
            Dictionary with task statistics
        """
        return {
            "total_tasks": self.get_task_count(),
            "completed_tasks": self.get_completed_count(),
            "incomplete_tasks": self.get_incomplete_count(),
            "completion_percentage": self._get_completion_percentage()
        }

    def _get_completion_percentage(self) -> float:
        """Calculate completion percentage.

        Returns:
            Completion percentage as a float (0.0 to 100.0)
        """
        total = self.get_task_count()
        if total == 0:
            return 0.0
        return (self.get_completed_count() / total) * 100