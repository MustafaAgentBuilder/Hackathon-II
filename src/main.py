"""Main application entry point for the Todo CLI application.

This module provides the command-line interface for the todo application,
handling argument parsing, command routing, and application lifecycle.
"""

import argparse
import sys
from typing import List, Optional

from src.services.command_parser import CommandParser
from src.services.display_service import DisplayService
from src.models.task_list import TaskList
from src.lib.exceptions import TodoError, ValidationError, InvalidCommandError


class TodoApplication:
    """Main application class for the Todo CLI.

    This class orchestrates the command-line interface, handling argument parsing,
    command execution, and error handling.
    """

    def __init__(self):
        """Initialize the Todo application."""
        self.command_parser = CommandParser()
        self.display_service = DisplayService()
        self.task_list = TaskList()

    def parse_arguments(self, args: Optional[List[str]] = None) -> argparse.Namespace:
        """Parse command-line arguments using argparse.

        Args:
            args: List of arguments to parse (defaults to sys.argv[1:])

        Returns:
            Parsed arguments namespace
        """
        parser = argparse.ArgumentParser(
            prog="todo",
            description="A simple command-line todo application",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  %(prog)s add-task "Buy groceries" "Get milk and eggs"
  %(prog)s list-tasks
  %(prog)s complete-task 1
  %(prog)s update-task 2 "Updated title"
  %(prog)s delete-task 3
  %(prog)s help

For more help on a specific command: %(prog)s help <command>
            """
        )

        # Add global options
        parser.add_argument(
            "--version",
            action="version",
            version="%(prog)s 1.0.0"
        )

        parser.add_argument(
            "--verbose",
            action="store_true",
            help="Enable verbose output"
        )

        parser.add_argument(
            "--no-color",
            action="store_true",
            help="Disable colored output"
        )

        # Add commands as subparsers
        subparsers = parser.add_subparsers(
            dest="command",
            help="Available commands",
            metavar="COMMAND"
        )

        # Add-task command
        add_parser = subparsers.add_parser(
            "add-task",
            help="Add a new task",
            description="Add a new task to the todo list"
        )
        add_parser.add_argument(
            "title",
            help="Task title (required)"
        )
        add_parser.add_argument(
            "description",
            nargs="*",
            help="Task description (optional, can contain spaces)"
        )

        # List-tasks command
        list_parser = subparsers.add_parser(
            "list-tasks",
            help="List all tasks",
            description="Display all tasks with their status"
        )
        list_parser.add_argument(
            "--completed-only",
            action="store_true",
            help="Show only completed tasks"
        )
        list_parser.add_argument(
            "--incomplete-only",
            action="store_true",
            help="Show only incomplete tasks"
        )

        # Complete-task command
        complete_parser = subparsers.add_parser(
            "complete-task",
            help="Mark task as completed",
            description="Mark a task as completed by its ID"
        )
        complete_parser.add_argument(
            "task_id",
            type=int,
            help="ID of the task to complete"
        )

        # Uncomplete-task command
        uncomplete_parser = subparsers.add_parser(
            "uncomplete-task",
            help="Mark task as incomplete",
            description="Mark a task as incomplete by its ID"
        )
        uncomplete_parser.add_argument(
            "task_id",
            type=int,
            help="ID of the task to mark as incomplete"
        )

        # Update-task command
        update_parser = subparsers.add_parser(
            "update-task",
            help="Update task title",
            description="Update the title of an existing task"
        )
        update_parser.add_argument(
            "task_id",
            type=int,
            help="ID of the task to update"
        )
        update_parser.add_argument(
            "title",
            help="New task title"
        )

        # Delete-task command
        delete_parser = subparsers.add_parser(
            "delete-task",
            help="Delete a task",
            description="Remove a task from the todo list"
        )
        delete_parser.add_argument(
            "task_id",
            type=int,
            help="ID of the task to delete"
        )

        # Help command
        help_parser = subparsers.add_parser(
            "help",
            help="Show help information",
            description="Show help for commands or general usage"
        )
        help_parser.add_argument(
            "command_name",
            nargs="?",
            help="Command to get help for"
        )

        # Parse arguments
        if args is None:
            args = sys.argv[1:]

        return parser.parse_args(args)

    def execute_command(self, args: argparse.Namespace) -> int:
        """Execute the parsed command.

        Args:
            args: Parsed command-line arguments

        Returns:
            Exit code (0 for success, non-zero for error)
        """
        try:
            # Configure display service based on arguments
            if args.no_color:
                self.display_service.use_colors = False

            # Route to appropriate command handler
            if not args.command or args.command == "help":
                return self.handle_help(args)
            elif args.command == "add-task":
                return self.handle_add_task(args)
            elif args.command == "list-tasks":
                return self.handle_list_tasks(args)
            elif args.command == "complete-task":
                return self.handle_complete_task(args)
            elif args.command == "uncomplete-task":
                return self.handle_uncomplete_task(args)
            elif args.command == "update-task":
                return self.handle_update_task(args)
            elif args.command == "delete-task":
                return self.handle_delete_task(args)
            else:
                print(f"Unknown command: {args.command}", file=sys.stderr)
                return 1

        except TodoError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1
        except KeyboardInterrupt:
            print("\nOperation cancelled by user", file=sys.stderr)
            return 130
        except Exception as e:
            if args.verbose:
                import traceback
                traceback.print_exc()
            else:
                print(f"Unexpected error: {e}", file=sys.stderr)
            return 1

    def handle_help(self, args: argparse.Namespace) -> int:
        """Handle help command.

        Args:
            args: Parsed command-line arguments

        Returns:
            Exit code
        """
        if hasattr(args, 'command_name') and args.command_name:
            # Show help for specific command
            try:
                help_text = self.command_parser.generate_command_help(args.command_name)
                print(help_text)
            except InvalidCommandError:
                print(f"Unknown command: {args.command_name}", file=sys.stderr)
                return 1
        else:
            # Show general help
            help_text = self.command_parser.generate_help()
            print(help_text)

        return 0

    def handle_add_task(self, args: argparse.Namespace) -> int:
        """Handle add-task command.

        Args:
            args: Parsed command-line arguments

        Returns:
            Exit code
        """
        description = " ".join(args.description) if args.description else ""
        task_id = self.task_list.add_task(args.title, description)

        if args.verbose:
            task = self.task_list.get_task(task_id)
            print(f"Added task {task_id}:")
            print(self.display_service.format_task(task))
        else:
            print(f"Task {task_id} added successfully")

        return 0

    def handle_list_tasks(self, args: argparse.Namespace) -> int:
        """Handle list-tasks command.

        Args:
            args: Parsed command-line arguments

        Returns:
            Exit code
        """
        if args.completed_only:
            formatted = self.display_service.format_filtered_task_list(
                self.task_list, filter_completed=True
            )
        elif args.incomplete_only:
            formatted = self.display_service.format_filtered_task_list(
                self.task_list, filter_completed=False
            )
        else:
            formatted = self.display_service.format_task_list(self.task_list)

        print(formatted)

        # Show summary if verbose
        if args.verbose:
            print()
            print(self.display_service.format_status_summary(self.task_list))

        return 0

    def handle_complete_task(self, args: argparse.Namespace) -> int:
        """Handle complete-task command.

        Args:
            args: Parsed command-line arguments

        Returns:
            Exit code
        """
        try:
            self.task_list.complete_task(args.task_id)

            if args.verbose:
                task = self.task_list.get_task(args.task_id)
                print(f"Completed task {args.task_id}:")
                print(self.display_service.format_task(task))
            else:
                print(f"Task {args.task_id} marked as completed")

            return 0
        except ValidationError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1

    def handle_uncomplete_task(self, args: argparse.Namespace) -> int:
        """Handle uncomplete-task command.

        Args:
            args: Parsed command-line arguments

        Returns:
            Exit code
        """
        try:
            self.task_list.uncomplete_task(args.task_id)

            if args.verbose:
                task = self.task_list.get_task(args.task_id)
                print(f"Marked task {args.task_id} as incomplete:")
                print(self.display_service.format_task(task))
            else:
                print(f"Task {args.task_id} marked as incomplete")

            return 0
        except ValidationError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1

    def handle_update_task(self, args: argparse.Namespace) -> int:
        """Handle update-task command.

        Args:
            args: Parsed command-line arguments

        Returns:
            Exit code
        """
        try:
            self.task_list.update_task(args.task_id, args.title)

            if args.verbose:
                task = self.task_list.get_task(args.task_id)
                print(f"Updated task {args.task_id}:")
                print(self.display_service.format_task(task))
            else:
                print(f"Task {args.task_id} updated")

            return 0
        except ValidationError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1

    def handle_delete_task(self, args: argparse.Namespace) -> int:
        """Handle delete-task command.

        Args:
            args: Parsed command-line arguments

        Returns:
            Exit code
        """
        try:
            task = self.task_list.get_task(args.task_id)
            self.task_list.delete_task(args.task_id)

            if args.verbose:
                print(f"Deleted task {args.task_id}:")
                print(self.display_service.format_task(task))
            else:
                print(f"Task {args.task_id} deleted")

            return 0
        except ValidationError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1

    def run(self, args: Optional[List[str]] = None) -> int:
        """Run the Todo application.

        Args:
            args: List of command-line arguments (defaults to sys.argv)

        Returns:
            Exit code
        """
        # Parse arguments
        parsed_args = self.parse_arguments(args)

        # Execute command
        return self.execute_command(parsed_args)


def main() -> int:
    """Main entry point for the Todo application.

    Returns:
        Exit code (0 for success, non-zero for error)
    """
    app = TodoApplication()
    return app.run()


def cli_main():
    """CLI entry point that exits with the return code.

    This function is suitable for use as a script entry point.
    """
    sys.exit(main())


if __name__ == "__main__":
    cli_main()