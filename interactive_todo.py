#!/usr/bin/env python3
"""
Interactive Todo Application - Live Terminal Interface

Run this file to get an interactive todo application where you can:
- Add, view, complete, update, and delete tasks
- See real-time updates in a table format
- Use simple commands like 'add', 'list', 'complete', 'update', 'delete'
"""

import sys
import os
from src.models.task import Task
from src.models.task_list import TaskList
from src.services.task_service import TaskService
from src.services.display_service import DisplayService
from src.lib.exceptions import TodoError, ValidationError, TaskNotFoundError

class InteractiveTodoApp:
    def __init__(self):
        """Initialize the interactive todo application."""
        self.task_service = TaskService()
        self.display_service = DisplayService()
        self.running = True

    def display_banner(self):
        """Display the application banner."""
        print("\n" + "="*60)
        print("🎯 INTERACTIVE TODO APPLICATION - PHASE 1")
        print("="*60)
        print("Commands: add, list, complete, update, delete, help, quit")
        print("Type 'help' for more information")
        print("="*60 + "\n")

    def display_help(self):
        """Display help information."""
        print("\n📋 AVAILABLE COMMANDS:")
        print("-" * 40)
        print("  add <title> [description]     Add a new task")
        print("  list [all|completed|incomplete]  List tasks")
        print("  complete <id>                  Mark task as complete")
        print("  update <id> <title>             Update task title")
        print("  delete <id>                    Delete a task")
        print("  search <term>                  Search tasks")
        print("  stats                          Show statistics")
        print("  clear                          Clear screen")
        print("  help                           Show this help")
        print("  quit                           Exit application")
        print("-" * 40)
        print()

    def display_tasks_table(self, tasks=None):
        """Display tasks in a table format."""
        if tasks is None:
            tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("\n📝 No tasks yet. Add your first task with 'add <title>'")
            return

        print("\n📋 TODO LIST:")
        print("-" * 80)
        print(f"{'ID':<4} {'STATUS':<8} {'TITLE':<30} {'DESCRIPTION':<35}")
        print("-" * 80)

        for task in tasks:
            status = "☑ DONE" if task.completed else "☐ TODO"
            title = (task.title[:27] + "...") if len(task.title) > 30 else task.title
            desc = (task.description[:32] + "...") if len(task.description) > 35 else task.description
            desc = desc if desc else "—"

            print(f"{task.id:<4} {status:<8} {title:<30} {desc:<35}")

        print("-" * 80)

    def add_task(self, args):
        """Add a new task."""
        if not args:
            print("❌ Usage: add <title> [description]")
            return

        title = args[0]
        description = " ".join(args[1:]) if len(args) > 1 else ""

        try:
            task_id = self.task_service.add_task(title, description)
            print(f"✅ Task {task_id} added successfully!")
            print(f"   Title: {title}")
            if description:
                print(f"   Description: {description}")
        except ValidationError as e:
            print(f"❌ Error: {e}")

    def list_tasks(self, args=None):
        """List tasks with optional filtering."""
        if not args:
            self.display_tasks_table()
            return

        filter_type = args[0].lower()

        if filter_type == "completed":
            tasks = self.task_service.get_completed_tasks()
            print("\n✅ COMPLETED TASKS:")
        elif filter_type == "incomplete":
            tasks = self.task_service.get_incomplete_tasks()
            print("\n☐ INCOMPLETE TASKS:")
        else:
            print("❌ Usage: list [completed|incomplete|all]")
            return

        self.display_tasks_table(tasks)

    def complete_task(self, args):
        """Mark a task as complete."""
        if not args:
            print("❌ Usage: complete <task_id>")
            return

        try:
            task_id = int(args[0])
            task = self.task_service.get_task(task_id)

            if task.completed:
                print(f"ℹ️  Task {task_id} is already completed!")
            else:
                self.task_service.complete_task(task_id)
                print(f"✅ Task {task_id} marked as completed!")
                print(f"   {task.title}")

        except (ValueError, IndexError):
            print("❌ Please provide a valid task ID number")
        except TaskNotFoundError:
            print(f"❌ Task {args[0]} not found")
        except ValidationError as e:
            print(f"❌ Error: {e}")

    def update_task(self, args):
        """Update a task title."""
        if len(args) < 2:
            print("❌ Usage: update <task_id> <new_title>")
            return

        try:
            task_id = int(args[0])
            new_title = " ".join(args[1:])

            # Get the task for display
            old_task = self.task_service.get_task(task_id)
            old_title = old_task.title

            self.task_service.update_task(task_id, new_title, old_task.description)
            print(f"✅ Task {task_id} updated successfully!")
            print(f"   Old title: {old_title}")
            print(f"   New title: {new_title}")

        except (ValueError, IndexError):
            print("❌ Usage: update <task_id> <new_title>")
        except TaskNotFoundError:
            print(f"❌ Task {args[0]} not found")
        except ValidationError as e:
            print(f"❌ Error: {e}")

    def delete_task(self, args):
        """Delete a task."""
        if not args:
            print("❌ Usage: delete <task_id>")
            return

        try:
            task_id = int(args[0])
            task = self.task_service.get_task(task_id)

            # Confirm deletion
            print(f"🗑️  Are you sure you want to delete Task {task_id}: '{task.title}'? (y/n)")
            confirm = input().strip().lower()

            if confirm in ['y', 'yes']:
                deleted_task = self.task_service.delete_task(task_id)
                print(f"✅ Task {task_id} deleted successfully!")
                print(f"   Deleted: {deleted_task.title}")
            else:
                print("❌ Task deletion cancelled")

        except (ValueError, IndexError):
            print("❌ Please provide a valid task ID number")
        except TaskNotFoundError:
            print(f"❌ Task {args[0]} not found")
        except ValidationError as e:
            print(f"❌ Error: {e}")

    def search_tasks(self, args):
        """Search for tasks."""
        if not args:
            print("❌ Usage: search <search_term>")
            return

        search_term = " ".join(args)

        try:
            title_results = self.task_service.search_tasks_by_title(search_term)
            desc_results = self.task_service.search_tasks_by_description(search_term)

            # Combine results and remove duplicates
            all_results = list({task.id: task for task in title_results + desc_results}.values())

            if all_results:
                print(f"\n🔍 Search Results for '{search_term}':")
                self.display_tasks_table(all_results)
            else:
                print(f"\n🔍 No tasks found containing '{search_term}'")

        except ValidationError as e:
            print(f"❌ Error: {e}")

    def show_statistics(self):
        """Show task statistics."""
        stats = self.task_service.get_task_statistics()

        print("\n📊 TASK STATISTICS:")
        print("-" * 30)
        print(f"Total Tasks:     {stats['total_tasks']}")
        print(f"Completed:       {stats['completed_tasks']}")
        print(f"Incomplete:     {stats['incomplete_tasks']}")

        if stats['total_tasks'] > 0:
            percentage = (stats['completed_tasks'] / stats['total_tasks']) * 100
            print(f"Completion Rate: {percentage:.1f}%")

        print("-" * 30)

    def clear_screen(self):
        """Clear the terminal screen."""
        os.system('cls' if os.name == 'nt' else 'clear')

    def process_command(self, command_line):
        """Process a single command."""
        if not command_line.strip():
            return

        parts = command_line.strip().split()
        command = parts[0].lower()
        args = parts[1:] if len(parts) > 1 else []

        if command in ['quit', 'exit', 'q']:
            self.running = False
            print("\n👋 Goodbye! Thanks for using Interactive Todo!")

        elif command == 'help' or command == 'h':
            self.display_help()

        elif command == 'add' or command == 'a':
            self.add_task(args)

        elif command == 'list' or command == 'l':
            self.list_tasks(args)

        elif command == 'complete' or command == 'c':
            self.complete_task(args)

        elif command == 'update' or command == 'u':
            self.update_task(args)

        elif command == 'delete' or command == 'd':
            self.delete_task(args)

        elif command == 'search' or command == 's':
            self.search_tasks(args)

        elif command == 'stats' or command == 'st':
            self.show_statistics()

        elif command == 'clear' or command == 'cls':
            self.clear_screen()

        else:
            print(f"❌ Unknown command: '{command}'")
            print("   Type 'help' to see available commands")

    def run(self):
        """Run the interactive todo application."""
        try:
            self.display_banner()

            while self.running:
                # Display current tasks
                if self.task_service.get_task_count() > 0:
                    self.display_tasks_table()

                # Show prompt
                try:
                    command = input("\n🎯 Enter command (or 'help'): ").strip()
                    self.process_command(command)
                except KeyboardInterrupt:
                    print("\n\n👋 Goodbye! Thanks for using Interactive Todo!")
                    break
                except EOFError:
                    print("\n\n👋 Goodbye! Thanks for using Interactive Todo!")
                    break

        except Exception as e:
            print(f"\n❌ Unexpected error: {e}")
            print("Please try restarting the application.")


def main():
    """Main entry point for the interactive todo application."""
    print("🚀 Starting Interactive Todo Application...")
    app = InteractiveTodoApp()
    app.run()


if __name__ == "__main__":
    main()