# Data Model: Phase 1 Console Todo Application

**Date**: December 9, 2025
**Purpose**: Define data structures for Phase 1 with evolution considerations
**Status**: Complete

## Core Entities

### Task Entity

```python
from datetime import datetime
from typing import Optional

class Task:
    """
    Represents a single todo item with evolution-ready structure.
    Designed for Phase I console use but compatible with future phases.
    """

    def __init__(
        self,
        id: int,
        title: str,
        description: str = "",
        completed: bool = False,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None
    ):
        self.id = id                      # Sequential, never reused
        self.title = title                # 1-200 characters
        self.description = description    # Optional, max 1000 characters
        self.completed = completed        # Boolean completion status
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()

    def mark_complete(self) -> None:
        """Mark task as completed and update timestamp."""
        self.completed = True
        self.updated_at = datetime.now()

    def mark_incomplete(self) -> None:
        """Mark task as incomplete and update timestamp."""
        self.completed = False
        self.updated_at = datetime.now()

    def update_title(self, new_title: str) -> None:
        """Update task title and timestamp."""
        self.title = new_title
        self.updated_at = datetime.now()

    def to_dict(self) -> dict:
        """Convert to dictionary for future serialization."""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
```

### TaskList Entity

```python
from typing import List, Optional
from .task import Task

class TaskList:
    """
    Collection manager for Task objects with evolution-ready design.
    Maintains sequential numbering and provides core operations.
    """

    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Add new task with sequential ID."""
        task = Task(
            id=self._next_id,
            title=title,
            description=description
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Retrieve task by ID, returns None if not found."""
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def delete_task_by_id(self, task_id: int) -> bool:
        """Delete task by ID, returns True if deleted."""
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False

    def get_all_tasks(self) -> List[Task]:
        """Return list of all tasks."""
        return self._tasks.copy()

    def get_pending_tasks(self) -> List[Task]:
        """Return list of incomplete tasks."""
        return [task for task in self._tasks if not task.completed]

    def get_completed_tasks(self) -> List[Task]:
        """Return list of completed tasks."""
        return [task for task in self._tasks if task.completed]

    def get_task_count(self) -> int:
        """Return total number of tasks."""
        return len(self._tasks)

    def clear_all(self) -> None:
        """Clear all tasks and reset ID counter."""
        self._tasks.clear()
        self._next_id = 1

    def to_dict_list(self) -> List[dict]:
        """Convert all tasks to dictionaries for serialization."""
        return [task.to_dict() for task in self._tasks]
```

## Data Validation Rules

### Task Title Validation
- **Required**: Must not be empty or whitespace only
- **Length**: 1-200 characters
- **Characters**: Supports unicode for internationalization
- **Trimming**: Leading/trailing whitespace automatically trimmed

### Task Description Validation
- **Optional**: Can be empty string
- **Length**: Maximum 1000 characters
- **Characters**: Supports unicode for internationalization

### Task ID Rules
- **Sequential**: Starts at 1, increments by 1
- **Never Reused**: Deleted task IDs are not reassigned
- **Type**: Integer positive values only

## Evolution Considerations

### Phase II Migration (Web API)
- **Task.to_dict()**: Ready for JSON serialization
- **TaskList**: Compatible with database ORM patterns
- **Validation**: Business rules separated from interface logic

### Phase III Integration (AI Chatbot)
- **Natural Language**: Title and description fields support NLP processing
- **State Management**: Clear completion status for AI understanding
- **Metadata**: Timestamps ready for temporal queries

### Phase IV/V Scaling (Cloud Native)
- **Serialization**: Dictionary conversion ready for persistence
- **Performance**: List structure optimized for common operations
- **Concurrency**: Thread-safe operations can be added without structural changes

### Database Schema Alignment
Future database schema will mirror these entities:
```sql
-- Anticipated Phase II+ database structure
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Performance Characteristics

### Memory Usage
- **Per Task**: ~1KB including metadata
- **Scaling**: Linear with task count
- **Phase I Target**: Supports 1000+ tasks comfortably

### Operation Complexity
- **Add Task**: O(1) - append to list
- **Get by ID**: O(n) - linear search (acceptable for Phase I)
- **List All**: O(1) - return list reference
- **Delete by ID**: O(n) - find and remove

### Optimization Opportunities
- **Phase II+**: Consider dictionary indexing for O(1) lookups
- **Database Migration**: Direct mapping to relational schema
- **Caching**: In-memory structures ideal for cache layer

## Error Handling Strategy

### Validation Errors
- Empty task titles → ValidationError with helpful message
- Over-length titles/descriptions → ValidationError with limits
- Invalid task IDs → TaskNotFoundError

### Business Logic Errors
- Duplicate task titles → Allowed (users may want similar tasks)
- Completing non-existent task → TaskNotFoundError
- Updating non-existent task → TaskNotFoundError

## Testing Strategy

### Unit Test Coverage
- Task entity methods and validation
- TaskList collection operations
- Edge cases (empty lists, boundary conditions)
- Error handling and validation

### Integration Test Scenarios
- Complete user workflows from specification
- Performance testing with 1000+ tasks
- Cross-platform compatibility validation