"""TaskList collection manager module.

This module defines the TaskList class which manages a collection of Task objects
with sequential ID management and comprehensive task operations.
"""

from typing import List, Optional, Iterator
from src.models.task import Task
from src.lib.exceptions import TaskNotFoundError, ValidationError


class TaskList:
    """Manages a collection of Task objects with sequential ID management.

    This class provides CRUD operations for tasks, maintains sequential IDs,
    and offers various query and filtering capabilities.

    Attributes:
        _tasks: Internal dictionary mapping task IDs to Task objects
        next_id: The next available ID for new tasks
    """

    def __init__(self, tasks: Optional[List[Task]] = None):
        """Initialize a new TaskList.

        Args:
            tasks: Optional list of existing tasks to initialize with

        Raises:
            ValidationError: If tasks contain duplicate IDs
        """
        self._tasks = {}
        self.next_id = 1

        if tasks:
            # Validate for duplicate IDs
            task_ids = [task.id for task in tasks]
            if len(task_ids) != len(set(task_ids)):
                raise ValidationError("task_ids", str(task_ids), "Duplicate task IDs are not allowed")

            # Add tasks and calculate next_id
            for task in tasks:
                self._tasks[task.id] = task
                if task.id >= self.next_id:
                    self.next_id = task.id + 1

    def __len__(self) -> int:
        """Return the number of tasks in the list.

        Returns:
            Number of tasks
        """
        return len(self._tasks)

    def __contains__(self, task_or_id) -> bool:
        """Check if a task or task ID exists in the list.

        Args:
            task_or_id: Task object or task ID to check

        Returns:
            True if task exists, False otherwise
        """
        if isinstance(task_or_id, Task):
            return task_or_id.id in self._tasks
        return task_or_id in self._tasks

    def __iter__(self) -> Iterator[Task]:
        """Return iterator over tasks sorted by ID.

        Returns:
            Iterator over Task objects
        """
        return iter(sorted(self._tasks.values(), key=lambda t: t.id))

    def __str__(self) -> str:
        """Return string representation of the task list.

        Returns:
            Summary string with task counts
        """
        total = len(self._tasks)
        completed = self.completed_count()
        incomplete = self.incomplete_count()
        return f"TaskList: {total} tasks ({completed} completed, {incomplete} incomplete)"

    def add_task(self, title: str, description: str = "") -> int:
        """Add a new task to the list.

        Args:
            title: Non-empty task title
            description: Optional task description (defaults to empty string)

        Returns:
            The ID assigned to the new task

        Raises:
            ValidationError: If title is empty or invalid
        """
        # Validate title
        if not isinstance(title, str):
            raise ValidationError("title", str(type(title)), "Title must be a string")
        if not title.strip():
            raise ValidationError("title", title, "Title cannot be empty")

        # Validate description
        if not isinstance(description, str):
            raise ValidationError("description", str(type(description)), "Description must be a string")

        # Create and store the task
        task = Task(id=self.next_id, title=title, description=description)
        self._tasks[self.next_id] = task

        # Increment next_id for future tasks
        assigned_id = self.next_id
        self.next_id += 1

        return assigned_id

    def get_task(self, task_id: int) -> Task:
        """Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The Task object with the given ID

        Raises:
            TaskNotFoundError: If task with given ID doesn't exist
            ValidationError: If task_id is not a positive integer
        """
        if not isinstance(task_id, int):
            raise ValidationError("task_id", str(type(task_id)), "Task ID must be an integer")
        if task_id <= 0:
            raise ValidationError("task_id", str(task_id), "Task ID must be positive")

        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)

        return self._tasks[task_id]

    def delete_task(self, task_id: int) -> Task:
        """Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            The deleted Task object

        Raises:
            TaskNotFoundError: If task with given ID doesn't exist
            ValidationError: If task_id is not a positive integer
        """
        if not isinstance(task_id, int):
            raise ValidationError("task_id", str(type(task_id)), "Task ID must be an integer")
        if task_id <= 0:
            raise ValidationError("task_id", str(task_id), "Task ID must be positive")

        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)

        deleted_task = self._tasks.pop(task_id)
        return deleted_task

    def clear_all(self) -> None:
        """Remove all tasks from the list and reset ID counter."""
        self._tasks.clear()
        self.next_id = 1

    def complete_task(self, task_id: int) -> None:
        """Mark a task as completed.

        Args:
            task_id: The ID of the task to complete

        Raises:
            TaskNotFoundError: If task with given ID doesn't exist
            ValidationError: If task_id is not a positive integer
        """
        task = self.get_task(task_id)
        task.mark_as_completed()

    def uncomplete_task(self, task_id: int) -> None:
        """Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark as incomplete

        Raises:
            TaskNotFoundError: If task with given ID doesn't exist
            ValidationError: If task_id is not a positive integer
        """
        task = self.get_task(task_id)
        task.mark_as_incomplete()

    def update_task_title(self, task_id: int, new_title: str) -> None:
        """Update the title of a task.

        Args:
            task_id: The ID of the task to update
            new_title: The new title for the task

        Raises:
            TaskNotFoundError: If task with given ID doesn't exist
            ValidationError: If task_id or new_title is invalid
        """
        task = self.get_task(task_id)
        task.update_title(new_title)

    def update_task_description(self, task_id: int, new_description: str) -> None:
        """Update the description of a task.

        Args:
            task_id: The ID of the task to update
            new_description: The new description for the task

        Raises:
            TaskNotFoundError: If task with given ID doesn't exist
            ValidationError: If task_id or new_description is invalid
        """
        task = self.get_task(task_id)
        task.update_description(new_description)

    def update_task(self, task_id: int, new_title: str) -> None:
        """Update the title of a task.

        This is a convenience method that delegates to update_task_title.
        It exists to match the interface expected by the main application.

        Args:
            task_id: The ID of the task to update
            new_title: The new title for the task

        Raises:
            TaskNotFoundError: If task with given ID doesn't exist
            ValidationError: If task_id or new_title is invalid
        """
        self.update_task_title(task_id, new_title)

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks in the list.

        Returns:
            List of all Task objects sorted by ID
        """
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def get_completed_tasks(self) -> List[Task]:
        """Get all completed tasks.

        Returns:
            List of completed Task objects sorted by ID
        """
        return sorted(
            [task for task in self._tasks.values() if task.completed],
            key=lambda t: t.id
        )

    def get_incomplete_tasks(self) -> List[Task]:
        """Get all incomplete tasks.

        Returns:
            List of incomplete Task objects sorted by ID
        """
        return sorted(
            [task for task in self._tasks.values() if not task.completed],
            key=lambda t: t.id
        )

    def task_count(self) -> int:
        """Get the total number of tasks.

        Returns:
            Total number of tasks
        """
        return len(self._tasks)

    def completed_count(self) -> int:
        """Get the number of completed tasks.

        Returns:
            Number of completed tasks
        """
        return sum(1 for task in self._tasks.values() if task.completed)

    def incomplete_count(self) -> int:
        """Get the number of incomplete tasks.

        Returns:
            Number of incomplete tasks
        """
        return sum(1 for task in self._tasks.values() if not task.completed)

    def find_tasks_by_title(self, title_pattern: str) -> List[Task]:
        """Find tasks whose titles contain the given pattern.

        Args:
            title_pattern: String pattern to search for in task titles

        Returns:
            List of Task objects whose titles contain the pattern

        Raises:
            ValidationError: If title_pattern is not a string
        """
        if not isinstance(title_pattern, str):
            raise ValidationError("title_pattern", str(type(title_pattern)), "Title pattern must be a string")

        pattern = title_pattern.lower()
        return [
            task for task in self._tasks.values()
            if pattern in task.title.lower()
        ]

    def find_tasks_by_description(self, description_pattern: str) -> List[Task]:
        """Find tasks whose descriptions contain the given pattern.

        Args:
            description_pattern: String pattern to search for in task descriptions

        Returns:
            List of Task objects whose descriptions contain the pattern

        Raises:
            ValidationError: If description_pattern is not a string
        """
        if not isinstance(description_pattern, str):
            raise ValidationError("description_pattern", str(type(description_pattern)), "Description pattern must be a string")

        pattern = description_pattern.lower()
        return [
            task for task in self._tasks.values()
            if pattern in task.description.lower()
        ]

    def get_tasks_created_in_last_days(self, days: int) -> List[Task]:
        """Get tasks created within the specified number of days.

        Args:
            days: Number of days to look back

        Returns:
            List of Task objects created within the time period

        Raises:
            ValidationError: If days is not a positive integer
        """
        if not isinstance(days, int):
            raise ValidationError("days", str(type(days)), "Days must be an integer")
        if days <= 0:
            raise ValidationError("days", str(days), "Days must be positive")

        from datetime import datetime, timedelta

        cutoff_date = datetime.now() - timedelta(days=days)
        return [
            task for task in self._tasks.values()
            if task.created_at >= cutoff_date
        ]

    def get_tasks_completed_in_last_days(self, days: int) -> List[Task]:
        """Get tasks completed within the specified number of days.

        Args:
            days: Number of days to look back

        Returns:
            List of completed Task objects completed within the time period

        Raises:
            ValidationError: If days is not a positive integer
        """
        if not isinstance(days, int):
            raise ValidationError("days", str(type(days)), "Days must be an integer")
        if days <= 0:
            raise ValidationError("days", str(days), "Days must be positive")

        from datetime import datetime, timedelta

        cutoff_date = datetime.now() - timedelta(days=days)
        return [
            task for task in self._tasks.values()
            if task.completed and task.updated_at >= cutoff_date
        ]

    def get_statistics(self) -> dict:
        """Get comprehensive statistics about the task list.

        Returns:
            Dictionary containing various statistics
        """
        total_tasks = len(self._tasks)
        completed_tasks = self.completed_count()
        incomplete_tasks = self.incomplete_count()

        # Calculate completion rate
        completion_rate = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0

        # Find oldest and newest tasks
        all_tasks = list(self._tasks.values())
        oldest_task = min(all_tasks, key=lambda t: t.created_at) if all_tasks else None
        newest_task = max(all_tasks, key=lambda t: t.created_at) if all_tasks else None

        # Calculate average age
        if all_tasks:
            from datetime import datetime
            now = datetime.now()
            total_age_seconds = sum((now - task.created_at).total_seconds() for task in all_tasks)
            avg_age_hours = total_age_seconds / len(all_tasks) / 3600
        else:
            avg_age_hours = 0

        return {
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "incomplete_tasks": incomplete_tasks,
            "completion_rate_percent": round(completion_rate, 2),
            "oldest_task_date": oldest_task.created_at if oldest_task else None,
            "newest_task_date": newest_task.created_at if newest_task else None,
            "average_age_hours": round(avg_age_hours, 2),
            "next_task_id": self.next_id
        }

    def export_to_dict_list(self) -> List[dict]:
        """Export all tasks to a list of dictionaries.

        Returns:
            List of dictionaries representing tasks
        """
        return [
            {
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "completed": task.completed,
                "created_at": task.created_at.isoformat(),
                "updated_at": task.updated_at.isoformat()
            }
            for task in self.get_all_tasks()
        ]

    def import_from_dict_list(self, task_data_list: List[dict]) -> None:
        """Import tasks from a list of dictionaries.

        Args:
            task_data_list: List of dictionaries containing task data

        Raises:
            ValidationError: If task data is invalid
        """
        # Clear current tasks
        self.clear_all()

        for task_data in task_data_list:
            # Validate required fields
            if not isinstance(task_data, dict):
                raise ValidationError("task_data", str(type(task_data)), "Task data must be a dictionary")

            required_fields = ["id", "title"]
            for field in required_fields:
                if field not in task_data:
                    raise ValidationError("task_data", str(task_data), f"Missing required field: {field}")

            # Create task from data
            from datetime import datetime

            task = Task(
                id=task_data["id"],
                title=task_data["title"],
                description=task_data.get("description", ""),
                completed=task_data.get("completed", False),
                created_at=datetime.fromisoformat(task_data["created_at"]) if "created_at" in task_data else None,
                updated_at=datetime.fromisoformat(task_data["updated_at"]) if "updated_at" in task_data else None
            )

            self._tasks[task.id] = task
            if task.id >= self.next_id:
                self.next_id = task.id + 1