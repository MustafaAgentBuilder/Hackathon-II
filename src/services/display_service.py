"""DisplayService module for formatted CLI output.

This module defines the DisplayService class which handles formatting of tasks
and task lists for command-line display with unicode checkmarks and various
customization options.
"""

from typing import List, Optional
from src.models.task import Task
from src.models.task_list import TaskList


class DisplayService:
    """Handles formatting of tasks and task lists for CLI display.

    This class provides formatted output methods with configurable symbols,
    colors, separators, and width constraints.
    """

    def __init__(
        self,
        completed_symbol: str = "☑",
        incomplete_symbol: str = "☐",
        separator: str = "\n",
        use_colors: bool = False,
        show_count: bool = False,
        max_width: int = 120,
        id_width: int = 3,
        description_width: int = 50
    ):
        """Initialize a new DisplayService.

        Args:
            completed_symbol: Symbol for completed tasks
            incomplete_symbol: Symbol for incomplete tasks
            separator: Separator between tasks
            use_colors: Whether to use ANSI color codes
            show_count: Whether to show task count
            max_width: Maximum line width for formatting
            id_width: Width allocated for task ID display
            description_width: Maximum width for task description
        """
        self.completed_symbol = completed_symbol
        self.incomplete_symbol = incomplete_symbol
        self.separator = separator
        self.use_colors = use_colors
        self.show_count = show_count
        self.max_width = max_width
        self.id_width = id_width
        self.description_width = description_width

        # Color codes for terminal output
        self.colors = {
            "reset": "\033[0m",
            "green": "\033[92m",
            "red": "\033[91m",
            "blue": "\033[94m",
            "yellow": "\033[93m",
            "cyan": "\033[96m",
            "bold": "\033[1m",
            "dim": "\033[2m"
        } if use_colors else {}

    def format_task(self, task: Task) -> str:
        """Format a single task for display.

        Args:
            task: The task to format

        Returns:
            Formatted task string
        """
        # Determine status symbol and color
        if task.completed:
            status_symbol = self._colorize(self.completed_symbol, "green")
            title_color = "dim"
        else:
            status_symbol = self._colorize(self.incomplete_symbol, "yellow")
            title_color = None

        # Format task ID and title
        id_str = str(task.id).rjust(self.id_width)
        title = task.title

        # Apply color to title if completed
        if title_color:
            title = self._colorize(title, title_color)

        # Build the base task line
        line = f"{status_symbol} {id_str}: {title}"

        # Add description if present
        if task.description:
            description = task.description
            # Truncate description if too long
            if len(description) > self.description_width:
                description = description[:self.description_width-3] + "..."
            line += f" {self._colorize(description, 'dim')}"

        # Ensure line doesn't exceed max_width
        if len(line) > self.max_width and self.max_width > 0:
            # Truncate intelligently
            line = self._truncate_line(line, self.max_width)

        return line

    def format_task_list(self, task_list: TaskList) -> str:
        """Format a task list for display.

        Args:
            task_list: The task list to format

        Returns:
            Formatted task list string
        """
        if not task_list or len(task_list) == 0:
            return "No tasks found. Start productive!"

        lines = []
        all_tasks = task_list.get_all_tasks()

        for task in all_tasks:
            formatted_task = self.format_task(task)
            lines.append(formatted_task)

        # Add separator between tasks (except after last one)
        result = self.separator.join(lines)

        # Add count information if requested
        if self.show_count:
            completed = task_list.completed_count()
            total = task_list.task_count()
            count_str = f" ({completed}/{total} tasks)"
            result += f"\n{self._colorize(count_str, 'blue')}"

        return result

    def format_status_summary(self, task_list: TaskList) -> str:
        """Format a status summary for the task list.

        Args:
            task_list: The task list to summarize

        Returns:
            Formatted status summary string
        """
        total = task_list.task_count()
        completed = task_list.completed_count()
        incomplete = total - completed

        percentage = (completed / total * 100) if total > 0 else 0

        return (
            f"Tasks: {completed} completed, {incomplete} incomplete, "
            f"{total} total ({percentage:.1f}% complete)"
        )

    def format_completion_percentage(self, task_list: TaskList) -> str:
        """Format completion percentage for display.

        Args:
            task_list: The task list to analyze

        Returns:
            Formatted completion percentage string
        """
        total = task_list.task_count()
        completed = task_list.completed_count()

        if total == 0:
            return "0% complete"

        percentage = (completed / total) * 100
        # Remove .0 for whole numbers to match test expectations
        if percentage.is_integer():
            return f"{int(percentage)}% complete"
        return f"{percentage:.1f}% complete"

    def format_task_statistics(self, task_list: TaskList) -> str:
        """Format detailed task statistics.

        Args:
            task_list: The task list to analyze

        Returns:
            Formatted statistics string
        """
        from datetime import datetime, timedelta

        total = task_list.task_count()
        completed = task_list.completed_count()
        incomplete = total - completed

        # Calculate age statistics
        all_tasks = task_list.get_all_tasks()
        if all_tasks:
            now = datetime.now()
            ages = [(now - task.created_at).total_seconds() for task in all_tasks]
            avg_age = sum(ages) / len(ages) / 86400  # Convert to days
            oldest_age = max(ages) / 86400  # Convert to days
            newest_age = min(ages) / 86400  # Convert to days
        else:
            avg_age = oldest_age = newest_age = 0

        return (
            f"Task Statistics:\n"
            f"  Total: {total}\n"
            f"  Completed: {completed}\n"
            f"  Incomplete: {incomplete}\n"
            f"  Average Age: {avg_age:.1f} days\n"
            f"  Oldest Task: {oldest_age:.1f} days\n"
            f"  Newest Task: {newest_age:.1f} days"
        )

    def print_task_list(self, task_list: TaskList) -> None:
        """Print formatted task list to stdout.

        Args:
            task_list: The task list to print
        """
        print(self.format_task_list(task_list))

    def print_task(self, task: Task) -> None:
        """Print formatted task to stdout.

        Args:
            task: The task to print
        """
        print(self.format_task(task))

    def print_status_summary(self, task_list: TaskList) -> None:
        """Print formatted status summary to stdout.

        Args:
            task_list: The task list to summarize
        """
        print(self.format_status_summary(task_list))

    def print_completion_percentage(self, task_list: TaskList) -> None:
        """Print formatted completion percentage to stdout.

        Args:
            task_list: The task list to analyze
        """
        print(self.format_completion_percentage(task_list))

    def print_task_statistics(self, task_list: TaskList) -> None:
        """Print formatted task statistics to stdout.

        Args:
            task_list: The task list to analyze
        """
        print(self.format_task_statistics(task_list))

    def format_task_header(self, title: str) -> str:
        """Format a header line for display.

        Args:
            title: The header title

        Returns:
            Formatted header string
        """
        border = "=" * len(title)
        return f"{self._colorize(border, 'cyan')}\n{self._colorize(title, 'bold')}\n{self._colorize(border, 'cyan')}"

    def format_task_footer(self) -> str:
        """Format a footer line for display.

        Returns:
            Formatted footer string
        """
        border = "=" * 50
        return self._colorize(border, "cyan")

    def _colorize(self, text: str, color: str) -> str:
        """Apply color to text.

        Args:
            text: Text to colorize
            color: Color name from self.colors

        Returns:
            Colorized text
        """
        if not self.use_colors or color not in self.colors:
            return text

        return f"{self.colors[color]}{text}{self.colors['reset']}"

    def _truncate_line(self, line: str, max_length: int) -> str:
        """Intelligently truncate a line to fit within max_length.

        Args:
            line: Line to truncate
            max_length: Maximum length for the line

        Returns:
            Truncated line
        """
        if len(line) <= max_length:
            return line

        # Add ellipsis to indicate truncation
        truncated = line[:max_length-3] + "..."
        return truncated

    def format_task_with_priority(self, task: Task, priority: Optional[str] = None) -> str:
        """Format a task with optional priority indicator.

        Args:
            task: The task to format
            priority: Optional priority level

        Returns:
            Formatted task string with priority
        """
        base_format = self.format_task(task)

        if priority:
            priority_str = f"[{priority.upper()}]"
            # Insert priority after the symbol but before ID
            parts = base_format.split(" ", 2)
            if len(parts) >= 2:
                return f"{parts[0]} {priority_str} {parts[1]}"

        return base_format

    def format_filtered_task_list(
        self,
        task_list: TaskList,
        filter_completed: Optional[bool] = None,
        filter_text: Optional[str] = None
    ) -> str:
        """Format a filtered task list.

        Args:
            task_list: The task list to format
            filter_completed: Filter by completion status (True/False/None)
            filter_text: Filter tasks containing this text (case insensitive)

        Returns:
            Formatted filtered task list string
        """
        tasks = task_list.get_all_tasks()

        # Apply filters
        if filter_completed is not None:
            tasks = [t for t in tasks if t.completed == filter_completed]

        if filter_text:
            filter_text_lower = filter_text.lower()
            tasks = [
                t for t in tasks
                if filter_text_lower in t.title.lower() or
                filter_text_lower in t.description.lower()
            ]

        if not tasks:
            return "No tasks match the specified criteria."

        # Create a temporary TaskList with filtered tasks
        filtered_list = TaskList()
        for task in tasks:
            filtered_list._tasks[task.id] = task

        return self.format_task_list(filtered_list)

    def create_progress_bar(self, current: int, total: int, width: int = 20) -> str:
        """Create a text-based progress bar.

        Args:
            current: Current progress
            total: Total items
            width: Width of the progress bar

        Returns:
            Progress bar string
        """
        if total == 0:
            return "[" + " " * width + "] 0%"

        progress = (current / total) * 100
        filled = int((progress / 100) * width)

        bar = ""
        for i in range(width):
            if i < filled:
                bar += self._colorize("█", "green")
            else:
                bar += self._colorize("░", "dim")

        percentage_text = f"{progress:.0f}%"
        return f"[{bar}] {self._colorize(percentage_text, 'bold')}"

    def format_loading_animation(self, message: str, frame: int = 0) -> str:
        """Create a loading animation frame.

        Args:
            message: Loading message
            frame: Animation frame number

        Returns:
            Animated loading string
        """
        frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
        frame_char = frames[frame % len(frames)]

        return f"{frame_char} {message}"

    def format_success_message(self, message: str) -> str:
        """Format a success message.

        Args:
            message: Success message

        Returns:
            Formatted success message
        """
        symbol = self._colorize("✓", "green")
        return f"{symbol} {self._colorize(message, 'green')}"

    def format_error_message(self, message: str) -> str:
        """Format an error message.

        Args:
            message: Error message

        Returns:
            Formatted error message
        """
        symbol = self._colorize("✗", "red")
        return f"{symbol} {self._colorize(message, 'red')}"

    def format_warning_message(self, message: str) -> str:
        """Format a warning message.

        Args:
            message: Warning message

        Returns:
            Formatted warning message
        """
        symbol = self._colorize("⚠", "yellow")
        return f"{symbol} {self._colorize(message, 'yellow')}"

    def format_info_message(self, message: str) -> str:
        """Format an info message.

        Args:
            message: Info message

        Returns:
            Formatted info message
        """
        symbol = self._colorize("ℹ", "blue")
        return f"{symbol} {self._colorize(message, 'blue')}"

    def format_prompt(self, prompt: str = "> ") -> str:
        """Format a command prompt.

        Args:
            prompt: Prompt string

        Returns:
            Formatted prompt string
        """
        return self._colorize(prompt, "cyan")

    def format_command_usage(self, command: str, args: List[str]) -> str:
        """Format command usage example.

        Args:
            command: Command name
            args: Command arguments

        Returns:
            Formatted usage string
        """
        cmd_color = self._colorize(command, "cyan")
        args_colorized = [
            self._colorize(f"<{arg}>", "yellow") for arg in args
        ]

        parts = [cmd_color] + args_colorized
        return " ".join(parts)

    def format_key_value_pair(self, key: str, value: str) -> str:
        """Format a key-value pair for display.

        Args:
            key: The key name
            value: The value

        Returns:
            Formatted key-value pair
        """
        key_color = self._colorize(f"{key}:", "bold")
        return f"{key_color} {value}"