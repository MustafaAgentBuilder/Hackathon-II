"""Task entity module.

This module defines the Task class which represents a single todo item
with all required attributes and methods for manipulation.
"""

from datetime import datetime
from typing import Optional


class Task:
    """Represents a single task in the todo list.

    Attributes:
        id: Unique positive integer identifier for the task
        title: Non-empty string title for the task
        description: Optional string description (defaults to empty string)
        completed: Boolean indicating if task is completed (defaults to False)
        created_at: Datetime when task was created
        updated_at: Datetime when task was last modified
    """

    def __init__(
        self,
        id: int,
        title: str,
        description: str = "",
        completed: bool = False,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
    ):
        """Initialize a new Task instance.

        Args:
            id: Unique positive integer identifier
            title: Non-empty string title
            description: Optional description (defaults to empty string)
            completed: Whether task is completed (defaults to False)
            created_at: Creation timestamp (auto-generated if None)
            updated_at: Last modification timestamp (auto-generated if None)

        Raises:
            ValueError: If id is not positive or title is empty
            TypeError: If parameters have incorrect types
        """
        # Validate ID
        if not isinstance(id, int):
            raise TypeError("Task ID must be an integer")
        if id <= 0:
            raise ValueError("Task ID must be a positive integer")

        # Validate title
        if not isinstance(title, str):
            raise TypeError("Task title must be a string")
        if not title.strip():
            raise ValueError("Task title cannot be empty")

        # Validate description
        if not isinstance(description, str):
            raise TypeError("Task description must be a string")

        # Validate completed
        if not isinstance(completed, bool):
            raise TypeError("Task completed must be a boolean")

        # Validate timestamps
        if created_at is not None and not isinstance(created_at, datetime):
            raise TypeError("Task created_at must be a datetime")
        if updated_at is not None and not isinstance(updated_at, datetime):
            raise TypeError("Task updated_at must be a datetime")

        # Set attributes
        self.id = id
        self.title = title.strip()
        self.description = description
        self.completed = completed

        # Auto-generate timestamps if not provided
        now = datetime.now()
        self.created_at = created_at if created_at is not None else now
        self.updated_at = updated_at if updated_at is not None else now

    def __str__(self) -> str:
        """Return string representation for user display.

        Returns:
            String in format 'id: title'
        """
        return f"{self.id}: {self.title}"

    def __repr__(self) -> str:
        """Return detailed string representation for debugging.

        Returns:
            String with all task attributes
        """
        return (
            f"Task(id={self.id}, title='{self.title}', "
            f"description='{self.description}', completed={self.completed}, "
            f"created_at={self.created_at!r}, updated_at={self.updated_at!r})"
        )

    def __eq__(self, other) -> bool:
        """Check if two tasks are equal based on ID.

        Args:
            other: Object to compare with

        Returns:
            True if other is a Task with same ID, False otherwise
        """
        if not isinstance(other, Task):
            return False
        return self.id == other.id

    def __hash__(self) -> int:
        """Return hash based on task ID.

        Returns:
            Hash of task ID
        """
        return hash(self.id)

    def format_for_display(self) -> str:
        """Format task for CLI display with status indicator.

        Returns:
            Formatted string with status checkbox, ID, title, and description
        """
        # Unicode checkboxes for status
        status_icon = "☑" if self.completed else "☐"

        # Build display string
        display_parts = [f"{status_icon} {self.id}: {self.title}"]

        # Add description if present
        if self.description:
            # Truncate description if too long for display
            max_desc_length = 50
            truncated_desc = self.description
            if len(self.description) > max_desc_length:
                truncated_desc = self.description[:max_desc_length-3] + "..."
            display_parts.append(f"   ({truncated_desc})")

        return " ".join(display_parts)

    def mark_as_completed(self) -> None:
        """Mark task as completed and update timestamp."""
        if not self.completed:
            self.completed = True
            self.updated_at = datetime.now()

    def mark_as_incomplete(self) -> None:
        """Mark task as incomplete and update timestamp."""
        if self.completed:
            self.completed = False
            self.updated_at = datetime.now()

    def update_title(self, new_title: str) -> None:
        """Update task title and timestamp.

        Args:
            new_title: New non-empty title for the task

        Raises:
            ValueError: If new_title is empty
            TypeError: If new_title is not a string
        """
        if not isinstance(new_title, str):
            raise TypeError("Task title must be a string")
        if not new_title.strip():
            raise ValueError("Task title cannot be empty")

        self.title = new_title.strip()
        self.updated_at = datetime.now()

    def update_description(self, new_description: str) -> None:
        """Update task description and timestamp.

        Args:
            new_description: New description for the task

        Raises:
            TypeError: If new_description is not a string
        """
        if not isinstance(new_description, str):
            raise TypeError("Task description must be a string")

        self.description = new_description
        self.updated_at = datetime.now()

    def toggle_completion(self) -> None:
        """Toggle task completion status and update timestamp."""
        self.completed = not self.completed
        self.updated_at = datetime.now()

    def is_completed(self) -> bool:
        """Check if task is completed.

        Returns:
            True if task is completed, False otherwise
        """
        return self.completed

    def age(self) -> float:
        """Calculate age of task in seconds since creation.

        Returns:
            Age in seconds (float)
        """
        return (datetime.now() - self.created_at).total_seconds()

    def days_since_creation(self) -> int:
        """Calculate days since task creation.

        Returns:
            Number of full days since creation
        """
        return int(self.age() / 86400)  # 86400 seconds in a day

    def days_since_updated(self) -> int:
        """Calculate days since task was last updated.

        Returns:
            Number of full days since last update
        """
        seconds_since_update = (datetime.now() - self.updated_at).total_seconds()
        return int(seconds_since_update / 86400)