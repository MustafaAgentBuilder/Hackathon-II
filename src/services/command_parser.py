"""CommandParser module for CLI argument parsing and validation.

This module defines the CommandParser class which handles parsing and validation
of command-line arguments for the todo application.
"""

from typing import Dict, Any, List, Optional
from src.lib.exceptions import ValidationError, InvalidCommandError


class Command:
    """Represents a parsed command with its action and arguments.

    Attributes:
        action: The command action name (e.g., "add-task")
        args: Dictionary of parsed arguments
    """

    def __init__(self, action: str, args: Dict[str, Any]):
        """Initialize a new Command.

        Args:
            action: The command action name
            args: Dictionary of parsed arguments
        """
        self.action = action
        self.args = args

    def __str__(self) -> str:
        """Return string representation of the command."""
        return f"Command({self.action}, {self.args})"

    def __repr__(self) -> str:
        """Return detailed string representation for debugging."""
        return f"Command(action='{self.action}', args={self.args})"

    def __eq__(self, other) -> bool:
        """Check if two commands are equal."""
        if not isinstance(other, Command):
            return False
        return self.action == other.action and self.args == other.args

    def has_argument(self, arg_name: str) -> bool:
        """Check if command has a specific argument.

        Args:
            arg_name: Name of the argument to check

        Returns:
            True if argument exists, False otherwise
        """
        return arg_name in self.args

    def get_argument(self, arg_name: str, default: Any = None) -> Any:
        """Get a specific argument value.

        Args:
            arg_name: Name of the argument to get
            default: Default value if argument doesn't exist

        Returns:
            The argument value or default

        Raises:
            KeyError: If argument doesn't exist and no default provided
        """
        if arg_name in self.args:
            return self.args[arg_name]
        if default is not None:
            return default
        raise KeyError(f"Argument '{arg_name}' not found")


class CommandParser:
    """Parses and validates CLI commands for the todo application.

    This class handles parsing of command-line arguments into Command objects
    with proper validation and error handling.
    """

    # Command definitions with their argument specifications
    COMMAND_DEFINITIONS = {
        "add-task": {
            "min_args": 1,
            "max_args": float('inf'),  # Unlimited arguments for description
            "arg_names": ["title", "description"],
            "description": "Add a new task to the list"
        },
        "list-tasks": {
            "min_args": 0,
            "max_args": 0,
            "arg_names": [],
            "description": "List all tasks"
        },
        "complete-task": {
            "min_args": 1,
            "max_args": 1,
            "arg_names": ["task_id"],
            "description": "Mark a task as completed"
        },
        "uncomplete-task": {
            "min_args": 1,
            "max_args": 1,
            "arg_names": ["task_id"],
            "description": "Mark a task as incomplete"
        },
        "update-task": {
            "min_args": 2,
            "max_args": 2,
            "arg_names": ["task_id", "title"],
            "description": "Update a task title"
        },
        "delete-task": {
            "min_args": 1,
            "max_args": 1,
            "arg_names": ["task_id"],
            "description": "Delete a task from the list"
        },
        "help": {
            "min_args": 0,
            "max_args": 1,
            "arg_names": ["command_name"],
            "description": "Show help information"
        }
    }

    # Command aliases
    COMMAND_ALIASES = {
        "add": "add-task",
        "ls": "list-tasks",
        "list": "list-tasks",
        "complete": "complete-task",
        "done": "complete-task",
        "uncomplete": "uncomplete-task",
        "undone": "uncomplete-task",
        "update": "update-task",
        "edit": "update-task",
        "rm": "delete-task",
        "remove": "delete-task",
        "del": "delete-task",
        "h": "help",
        "?": "help"
    }

    def __init__(self):
        """Initialize a new CommandParser."""
        # Create reverse lookup for aliases
        self._reverse_aliases = {v: k for k, v in self.COMMAND_ALIASES.items()}

    def parse(self, args: List[str]) -> Command:
        """Parse command-line arguments into a Command object.

        Args:
            args: List of command-line arguments (excluding program name)

        Returns:
            Parsed Command object

        Raises:
            InvalidCommandError: If command is unknown
            ValidationError: If arguments are invalid
        """
        if not args:
            # Default to help when no arguments provided
            return Command("help", {})

        # Normalize command name (case insensitive)
        command_name = args[0].lower()

        # Handle aliases
        if command_name in self.COMMAND_ALIASES:
            command_name = self.COMMAND_ALIASES[command_name]

        # Handle case insensitive matching
        matching_commands = [
            cmd for cmd in self.COMMAND_DEFINITIONS.keys()
            if cmd.lower() == command_name
        ]

        if not matching_commands:
            raise InvalidCommandError(args[0])

        command_name = matching_commands[0]
        command_def = self.COMMAND_DEFINITIONS[command_name]

        # Parse arguments
        parsed_args = self._parse_command_args(
            command_name, args[1:], command_def
        )

        return Command(command_name, parsed_args)

    def _parse_command_args(
        self, command_name: str, args: List[str], command_def: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Parse arguments for a specific command.

        Args:
            command_name: Name of the command
            args: Command arguments
            command_def: Command definition dictionary

        Returns:
            Dictionary of parsed arguments

        Raises:
            ValidationError: If arguments are invalid
        """
        min_args = command_def["min_args"]
        max_args = command_def["max_args"]
        arg_names = command_def["arg_names"]

        # Check argument count
        if len(args) < min_args:
            raise ValidationError(
                "arguments",
                str(len(args)),
                f"{command_name} requires at least {min_args} argument(s)"
            )

        # Check maximum arguments (handle infinity)
        if max_args != float('inf') and len(args) > max_args:
            raise ValidationError(
                "arguments",
                str(len(args)),
                f"{command_name} accepts at most {max_args} argument(s)"
            )

        parsed_args = {}

        # Parse based on command type
        if command_name == "add-task":
            parsed_args = self._parse_add_task_args(args)
        elif command_name in ["complete-task", "uncomplete-task"]:
            parsed_args = self._parse_task_id_args(args)
        elif command_name == "update-task":
            parsed_args = self._parse_update_task_args(args)
        elif command_name == "delete-task":
            parsed_args = self._parse_task_id_args(args)
        elif command_name == "help":
            parsed_args = self._parse_help_args(args)
        elif command_name == "list-tasks":
            parsed_args = {}
        else:
            # Default parsing for unknown commands
            for i, arg_name in enumerate(arg_names):
                if i < len(args):
                    parsed_args[arg_name] = args[i]

        return parsed_args

    def _parse_add_task_args(self, args: List[str]) -> Dict[str, str]:
        """Parse arguments for add-task command.

        Args:
            args: Command arguments

        Returns:
            Dictionary with title and description

        Raises:
            ValidationError: If title is empty or invalid
        """
        title = args[0]

        # Concatenate remaining arguments into description
        description_parts = args[1:] if len(args) > 1 else []
        description = " ".join(description_parts)

        # Validate title
        if not isinstance(title, str):
            raise ValidationError("title", str(type(title)), "Title must be a string")
        if not title.strip():
            raise ValidationError("title", title, "Title cannot be empty")

        # Validate description (all parts should be strings)
        for part in description_parts:
            if not isinstance(part, str):
                raise ValidationError("description", str(type(part)), "Description parts must be strings")

        return {"title": title.strip(), "description": description}

    def _parse_task_id_args(self, args: List[str]) -> Dict[str, int]:
        """Parse arguments for commands that take a task ID.

        Args:
            args: Command arguments

        Returns:
            Dictionary with task_id

        Raises:
            ValidationError: If task ID is invalid
        """
        task_id_str = args[0]

        # Validate task ID
        if not isinstance(task_id_str, str):
            raise ValidationError("task_id", str(type(task_id_str)), "Task ID must be a string")

        try:
            task_id = int(task_id_str)
        except ValueError:
            raise ValidationError("task_id", task_id_str, "Task ID must be a valid integer")

        if task_id <= 0:
            raise ValidationError("task_id", str(task_id), "Task ID must be a positive integer")

        return {"task_id": task_id}

    def _parse_update_task_args(self, args: List[str]) -> Dict[str, Any]:
        """Parse arguments for update-task command.

        Args:
            args: Command arguments

        Returns:
            Dictionary with task_id and title

        Raises:
            ValidationError: If arguments are invalid
        """
        task_id_str = args[0]
        title = args[1]

        # Parse task ID
        if not isinstance(task_id_str, str):
            raise ValidationError("task_id", str(type(task_id_str)), "Task ID must be a string")

        try:
            task_id = int(task_id_str)
        except ValueError:
            raise ValidationError("task_id", task_id_str, "Task ID must be a valid integer")

        if task_id <= 0:
            raise ValidationError("task_id", str(task_id), "Task ID must be a positive integer")

        # Validate title
        if not isinstance(title, str):
            raise ValidationError("title", str(type(title)), "Title must be a string")
        if not title.strip():
            raise ValidationError("title", title, "Title cannot be empty")

        return {"task_id": task_id, "title": title.strip()}

    def _parse_help_args(self, args: List[str]) -> Dict[str, Optional[str]]:
        """Parse arguments for help command.

        Args:
            args: Command arguments

        Returns:
            Dictionary with optional command_name
        """
        command_name = args[0] if args else None
        # Return empty dict if no command specified for cleaner interface
        return {} if command_name is None else {"command_name": command_name}

    def generate_help(self) -> str:
        """Generate comprehensive help text.

        Returns:
            Formatted help string
        """
        help_lines = [
            "Todo Application - Command Line Interface",
            "",
            "Available commands:",
            ""
        ]

        # Sort commands alphabetically
        commands = sorted(self.COMMAND_DEFINITIONS.keys())

        for command in commands:
            cmd_def = self.COMMAND_DEFINITIONS[command]
            aliases = self._get_aliases_for_command(command)

            help_lines.append(f"  {command:<15} {cmd_def['description']}")

            # Add aliases if any
            if aliases:
                alias_str = ", ".join(aliases)
                help_lines.append(f"  {'':<15} Aliases: {alias_str}")

            # Add usage information
            help_lines.append(f"  {'':<15} Usage: {self._get_command_usage(command)}")
            help_lines.append("")

        return "\n".join(help_lines)

    def generate_command_help(self, command_name: str) -> str:
        """Generate help text for a specific command.

        Args:
            command_name: Name of the command to get help for

        Returns:
            Formatted help string for the command

        Raises:
            InvalidCommandError: If command is unknown
        """
        # Normalize command name
        if command_name in self.COMMAND_ALIASES:
            command_name = self.COMMAND_ALIASES[command_name]

        if command_name not in self.COMMAND_DEFINITIONS:
            raise InvalidCommandError(command_name)

        cmd_def = self.COMMAND_DEFINITIONS[command_name]
        aliases = self._get_aliases_for_command(command_name)

        help_lines = [
            f"Command: {command_name}",
            "",
            f"Description: {cmd_def['description']}",
            "",
            f"Usage: {self._get_command_usage(command_name)}",
            ""
        ]

        if aliases:
            help_lines.append(f"Aliases: {', '.join(aliases)}")
            help_lines.append("")

        # Add argument details
        if cmd_def["arg_names"]:
            help_lines.append("Arguments:")
            for arg_name in cmd_def["arg_names"]:
                help_lines.append(f"  {arg_name}: {self._get_argument_description(arg_name)}")
        else:
            help_lines.append("This command takes no arguments.")

        return "\n".join(help_lines)

    def _get_aliases_for_command(self, command_name: str) -> List[str]:
        """Get all aliases for a command.

        Args:
            command_name: Name of the command

        Returns:
            List of alias names
        """
        return [
            alias for alias, cmd in self.COMMAND_ALIASES.items()
            if cmd == command_name
        ]

    def _get_command_usage(self, command_name: str) -> str:
        """Get usage string for a command.

        Args:
            command_name: Name of the command

        Returns:
            Usage string
        """
        if command_name == "add-task":
            return "add-task \"title\" [\"description\"]"
        elif command_name == "list-tasks":
            return "list-tasks"
        elif command_name == "complete-task":
            return "complete-task <task_id>"
        elif command_name == "uncomplete-task":
            return "uncomplete-task <task_id>"
        elif command_name == "update-task":
            return "update-task <task_id> \"new title\""
        elif command_name == "delete-task":
            return "delete-task <task_id>"
        elif command_name == "help":
            return "help [command_name]"
        else:
            arg_str = " ".join(f"<{arg}>" for arg in self.COMMAND_DEFINITIONS[command_name]["arg_names"])
            return f"{command_name} {arg_str}"

    def _get_argument_description(self, arg_name: str) -> str:
        """Get description for an argument name.

        Args:
            arg_name: Name of the argument

        Returns:
            Description string
        """
        descriptions = {
            "title": "The title of the task (required)",
            "description": "Optional description of the task",
            "task_id": "The ID number of the task (must be positive integer)",
            "command_name": "Optional command to get help for"
        }
        return descriptions.get(arg_name, "Argument description not available")

    def validate_command(self, command: Command) -> bool:
        """Validate a parsed command.

        Args:
            command: Command to validate

        Returns:
            True if command is valid

        Raises:
            ValidationError: If command is invalid
        """
        # Check if command action is known
        if command.action not in self.COMMAND_DEFINITIONS:
            raise InvalidCommandError(command.action)

        command_def = self.COMMAND_DEFINITIONS[command.action]

        # Validate required arguments
        for arg_name in command_def["arg_names"][:command_def["min_args"]]:
            if arg_name not in command.args:
                raise ValidationError(
                    arg_name,
                    "missing",
                    f"Required argument '{arg_name}' is missing"
                )

        # Additional validation based on command type
        if command.action == "add-task":
            return self._validate_add_task_command(command)
        elif command.action in ["complete-task", "uncomplete-task", "delete-task"]:
            return self._validate_task_id_command(command)
        elif command.action == "update-task":
            return self._validate_update_task_command(command)

        return True

    def _validate_add_task_command(self, command: Command) -> bool:
        """Validate add-task command.

        Args:
            command: Command to validate

        Returns:
            True if valid

        Raises:
            ValidationError: If invalid
        """
        title = command.args.get("title", "")
        description = command.args.get("description", "")

        if not title or not title.strip():
            raise ValidationError("title", title, "Title cannot be empty")

        return True

    def _validate_task_id_command(self, command: Command) -> bool:
        """Validate commands that take task ID.

        Args:
            command: Command to validate

        Returns:
            True if valid

        Raises:
            ValidationError: If invalid
        """
        task_id = command.args.get("task_id")

        if not isinstance(task_id, int) or task_id <= 0:
            raise ValidationError("task_id", str(task_id), "Task ID must be a positive integer")

        return True

    def _validate_update_task_command(self, command: Command) -> bool:
        """Validate update-task command.

        Args:
            command: Command to validate

        Returns:
            True if valid

        Raises:
            ValidationError: If invalid
        """
        task_id = command.args.get("task_id")
        title = command.args.get("title", "")

        if not isinstance(task_id, int) or task_id <= 0:
            raise ValidationError("task_id", str(task_id), "Task ID must be a positive integer")

        if not title or not title.strip():
            raise ValidationError("title", title, "Title cannot be empty")

        return True