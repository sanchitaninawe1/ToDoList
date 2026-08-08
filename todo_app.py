#!/usr/bin/env python3
"""
To-Do List Manager
------------------
A professional, modular, command-line To-Do List Application in Python.
This application demonstrates clean software engineering principles,
strict input validation, and robust exception handling, using only
Python's standard library.

Author: Sanchita Ninawe
Project: CodSoft Python Internship Task
"""

import sys
from datetime import datetime
import textwrap
from typing import Dict, List, Optional, Any

# Custom type alias for a Task
Task = Dict[str, Any]


def display_banner() -> None:
    """Displays a stylized application banner."""
    print("=" * 60)
    print("                     TO-DO LIST MANAGER")
    print("=" * 60)


def display_menu() -> None:
    """Displays the main menu options."""
    print("\n[ Main Menu ]")
    print("1. View Tasks")
    print("2. Add New Task")
    print("3. Mark Task as Completed")
    print("4. Edit Task")
    print("5. Delete Task")
    print("6. Search Tasks")
    print("7. View Statistics")
    print("8. Clear All Tasks")
    print("9. Exit")
    print("-" * 30)


def safe_input(prompt: str) -> str:
    """
    Safely gets user input, handling KeyboardInterrupt and EOFError gracefully
    by exiting the application with a clean, user-friendly message.
    """
    try:
        return input(prompt)
    except (KeyboardInterrupt, EOFError):
        print("\n\n[!] Operation cancelled or input stream closed. Exiting application. Goodbye!")
        sys.exit(0)


def generate_task_id(tasks: List[Task]) -> int:
    """
    Generates a unique, incremental task ID.
    If the list is empty, returns 1. Otherwise, returns max(ID) + 1.
    """
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def get_valid_priority() -> str:
    """
    Prompts the user to select a priority level (High, Medium, Low)
    and validates the choice.
    """
    while True:
        print("\nSelect Priority Level:")
        print("1. High")
        print("2. Medium")
        print("3. Low")
        choice = safe_input("Enter choice (1-3) [Default: Medium]: ").strip()

        if not choice:
            return "Medium"
        if choice == "1":
            return "High"
        elif choice == "2":
            return "Medium"
        elif choice == "3":
            return "Low"
        else:
            print("[Error] Invalid option. Please enter 1, 2, or 3.")


def get_valid_task_id(tasks: List[Task], prompt: str) -> Optional[int]:
    """
    Prompts the user for a task ID, validates that it is a positive integer,
    and checks if the ID exists in the task list.
    Returns the integer task ID if valid and found, otherwise returns None.
    """
    if not tasks:
        print("\n[Info] No tasks available to select.")
        return None

    while True:
        input_str = safe_input(prompt).strip()
        if not input_str:
            print("[Error] Input cannot be empty. Please enter a valid number or type 'cancel' to return.")
            continue
        
        if input_str.lower() == 'cancel':
            return None

        try:
            task_id = int(input_str)
            if task_id <= 0:
                print("[Error] Task ID must be a positive integer.")
                continue
        except ValueError:
            print("[Error] Invalid format. Please enter numbers only.")
            continue

        # Check if task ID exists
        if any(task["id"] == task_id for task in tasks):
            return task_id
        else:
            print(f"[Error] Task with ID {task_id} does not exist.")
            return None


def add_task(tasks: List[Task]) -> None:
    """
    Handles the workflow for creating a new task, including title uniqueness
    and validation, optional description capture, priority selection, and auto-ID generation.
    """
    print("\n--- Add New Task ---")
    
    # 1. Title Validation
    while True:
        title = safe_input("Enter Task Title (Required): ").strip()
        if not title:
            print("[Error] Task title cannot be blank.")
            continue
        
        # Check for duplicate titles (case-insensitive) to prevent redundancy
        if any(task["title"].lower() == title.lower() for task in tasks):
            print(f"[Error] A task with the title '{title}' already exists. Please choose a unique title.")
            continue
        break

    # 2. Description (Optional)
    description = safe_input("Enter Task Description (Optional): ").strip()

    # 3. Priority Selection
    priority = get_valid_priority()

    # 4. Generate metadata
    task_id = generate_task_id(tasks)
    date_created = datetime.now().strftime("%Y-%m-%d")

    # 5. Construct task dict
    new_task: Task = {
        "id": task_id,
        "title": title,
        "description": description if description else "N/A",
        "priority": priority,
        "status": "Pending",
        "created_at": date_created,
        "completed_at": "N/A"
    }

    tasks.append(new_task)
    print("\n[Success] Task Added Successfully.")
    print(f"Total Tasks: {len(tasks)}")


def view_tasks(tasks: List[Task]) -> None:
    """
    Displays all tasks formatted in a clean, readable command-line table.
    Implements text wrapping for long titles and descriptions.
    """
    if not tasks:
        print("\n" + "-" * 50)
        print("No tasks found.")
        print("-" * 50)
        return

    # Define column widths
    id_w = 4
    title_w = 25
    priority_w = 10
    status_w = 10
    created_w = 12

    header_border = "-" * (id_w + title_w + priority_w + status_w + created_w + 13)
    
    print("\n" + header_border)
    print(f"| {'ID':<{id_w}} | {'Title':<{title_w}} | {'Priority':<{priority_w}} | {'Status':<{status_w}} | {'Created':<{created_w}} |")
    print(header_border)

    for task in tasks:
        # Using textwrap to handle long titles safely without breaking the table structure
        wrapped_title = textwrap.wrap(task["title"], width=title_w)
        if not wrapped_title:
            wrapped_title = [""]

        # First line of wrapped title with other data fields
        print(f"| {task['id']:<{id_w}} | {wrapped_title[0]:<{title_w}} | {task['priority']:<{priority_w}} | {task['status']:<{status_w}} | {task['created_at']:<{created_w}} |")
        
        # Remaining lines of wrapped title (if any)
        for line in wrapped_title[1:]:
            print(f"| {'':<{id_w}} | {line:<{title_w}} | {'':<{priority_w}} | {'':<{status_w}} | {'':<{created_w}} |")
            
    print(header_border)
    print(f"Total Tasks: {len(tasks)}")


def mark_completed(tasks: List[Task]) -> None:
    """
    Marks a selected task as completed, setting its completion date to the current date.
    """
    print("\n--- Mark Task as Completed ---")
    task_id = get_valid_task_id(tasks, "Enter Task ID to mark completed: ")
    if task_id is None:
        return

    for task in tasks:
        if task["id"] == task_id:
            if task["status"] == "Completed":
                print(f"\n[Info] Task {task_id} is already completed.")
                return
            
            task["status"] = "Completed"
            task["completed_at"] = datetime.now().strftime("%Y-%m-%d")
            print("\n[Success] Task marked as completed.")
            
            # Show summary
            pending_count = sum(1 for t in tasks if t["status"] == "Pending")
            print(f"Pending Tasks: {pending_count}")
            break


def edit_task(tasks: List[Task]) -> None:
    """
    Edits the properties (Title, Description, Priority) of an existing task.
    Pressing Enter without input leaves the corresponding property unchanged.
    """
    print("\n--- Edit Task ---")
    task_id = get_valid_task_id(tasks, "Enter Task ID to edit: ")
    if task_id is None:
        return

    # Find the target task
    task_to_edit: Optional[Task] = None
    for task in tasks:
        if task["id"] == task_id:
            task_to_edit = task
            break

    if not task_to_edit:
        return

    print("\n[Editing Task Details. Press Enter to keep existing values]")
    print(f"Current Title: {task_to_edit['title']}")
    
    # Edit Title
    while True:
        new_title = safe_input("Enter New Title: ").strip()
        if not new_title:
            new_title = task_to_edit['title']
            break
        # Ensure new title doesn't duplicate another task's title
        if new_title.lower() != task_to_edit['title'].lower() and any(t['title'].lower() == new_title.lower() for t in tasks):
            print("[Error] A task with this title already exists. Please choose a unique title.")
            continue
        break

    # Edit Description
    print(f"Current Description: {task_to_edit['description']}")
    new_desc = safe_input("Enter New Description: ").strip()
    if not new_desc:
        new_desc = task_to_edit['description']

    # Edit Priority
    print(f"Current Priority: {task_to_edit['priority']}")
    change_priority = safe_input("Do you want to change the priority? (y/n) [Default: n]: ").strip().lower()
    if change_priority == 'y':
        new_priority = get_valid_priority()
    else:
        new_priority = task_to_edit['priority']

    # Apply changes
    task_to_edit['title'] = new_title
    task_to_edit['description'] = new_desc
    task_to_edit['priority'] = new_priority

    print("\n[Success] Task updated successfully.")


def delete_task(tasks: List[Task]) -> None:
    """
    Deletes a task from the list after receiving explicit user confirmation.
    """
    print("\n--- Delete Task ---")
    task_id = get_valid_task_id(tasks, "Enter Task ID to delete: ")
    if task_id is None:
        return

    # Find the task
    task_to_delete = None
    for task in tasks:
        if task["id"] == task_id:
            task_to_delete = task
            break

    if not task_to_delete:
        return

    # Explicit Confirmation
    confirm = safe_input(f"Are you sure you want to delete task '{task_to_delete['title']}'? (Y/N): ").strip().upper()
    if confirm == 'Y':
        tasks.remove(task_to_delete)
        print("\n[Success] Task deleted successfully.")
        print(f"Total Tasks Remaining: {len(tasks)}")
    else:
        print("\n[Info] Deletion cancelled.")


def search_tasks(tasks: List[Task]) -> None:
    """
    Allows filtering and displaying tasks by Title, Priority, or Status.
    """
    if not tasks:
        print("\n[Info] No tasks available to search.")
        return

    print("\n--- Search Tasks ---")
    print("Search by:")
    print("1. Task Title (partial match)")
    print("2. Priority")
    print("3. Status")
    choice = safe_input("Enter choice (1-3): ").strip()

    filtered_tasks: List[Task] = []
    
    if choice == "1":
        query = safe_input("Enter search phrase: ").strip().lower()
        if not query:
            print("[Error] Search term cannot be empty.")
            return
        filtered_tasks = [t for t in tasks if query in t["title"].lower()]
    elif choice == "2":
        print("\nSelect Priority to filter:")
        print("1. High")
        print("2. Medium")
        print("3. Low")
        p_choice = safe_input("Enter choice (1-3): ").strip()
        priority_map = {"1": "High", "2": "Medium", "3": "Low"}
        priority = priority_map.get(p_choice)
        if not priority:
            print("[Error] Invalid priority option chosen.")
            return
        filtered_tasks = [t for t in tasks if t["priority"] == priority]
    elif choice == "3":
        print("\nSelect Status to filter:")
        print("1. Pending")
        print("2. Completed")
        s_choice = safe_input("Enter choice (1-2): ").strip()
        status_map = {"1": "Pending", "2": "Completed"}
        status = status_map.get(s_choice)
        if not status:
            print("[Error] Invalid status option chosen.")
            return
        filtered_tasks = [t for t in tasks if t["status"] == status]
    else:
        print("[Error] Invalid option chosen.")
        return

    print(f"\nSearch results found: {len(filtered_tasks)}")
    view_tasks(filtered_tasks)


def display_statistics(tasks: List[Task]) -> None:
    """
    Calculates and displays core metrics of the tasks list:
    total tasks, completion counts/percentages, and priority distribution.
    """
    total = len(tasks)
    
    if total == 0:
        print("\n==================================")
        print("        TASK STATISTICS")
        print("==================================")
        print("Total Tasks           : 0")
        print("Completed Tasks       : 0")
        print("Pending Tasks         : 0")
        print("Completion Percentage : 0.00%")
        print("High Priority Tasks   : 0")
        print("Medium Priority Tasks : 0")
        print("Low Priority Tasks    : 0")
        print("==================================")
        return

    completed = sum(1 for t in tasks if t["status"] == "Completed")
    pending = total - completed
    completion_rate = (completed / total) * 100

    high_priority = sum(1 for t in tasks if t["priority"] == "High")
    medium_priority = sum(1 for t in tasks if t["priority"] == "Medium")
    low_priority = sum(1 for t in tasks if t["priority"] == "Low")

    print("\n==================================")
    print("        TASK STATISTICS")
    print("==================================")
    print(f"Total Tasks           : {total}")
    print(f"Completed Tasks       : {completed}")
    print(f"Pending Tasks         : {pending}")
    print(f"Completion Percentage : {completion_rate:.2f}%")
    print(f"High Priority Tasks   : {high_priority}")
    print(f"Medium Priority Tasks : {medium_priority}")
    print(f"Low Priority Tasks    : {low_priority}")
    print("==================================")


def clear_all_tasks(tasks: List[Task]) -> None:
    """
    Clears all tasks in the list after a strict user confirmation prompt.
    """
    if not tasks:
        print("\n[Info] Task list is already empty.")
        return

    print("\n--- Clear All Tasks ---")
    confirm = safe_input("Are you sure you want to clear all tasks? This action is irreversible. (Y/N): ").strip().upper()
    if confirm == 'Y':
        tasks.clear()
        print("\n[Success] All tasks cleared successfully.")
        print(f"Total Tasks: {len(tasks)}")
    else:
        print("\n[Info] Operation cancelled. Tasks preserved.")


def main() -> None:
    """Main execution loop for the To-Do List Application."""
    # Local state representing the in-memory task database
    task_list: List[Task] = []

    display_banner()

    while True:
        display_menu()
        choice = safe_input("Enter your choice (1-9): ").strip()

        if choice == "1":
            view_tasks(task_list)
        elif choice == "2":
            add_task(task_list)
        elif choice == "3":
            mark_completed(task_list)
        elif choice == "4":
            edit_task(task_list)
        elif choice == "5":
            delete_task(task_list)
        elif choice == "6":
            search_tasks(task_list)
        elif choice == "7":
            display_statistics(task_list)
        elif choice == "8":
            clear_all_tasks(task_list)
        elif choice == "9":
            print("\nExiting To-Do List Manager. Have a productive day!")
            break
        else:
            print("\n[Error] Invalid input. Please enter a number between 1 and 9.")
        
        # Add visual divider between menu runs
        print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
