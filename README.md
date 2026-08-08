# To-Do List Application

A professional, modular, command-line To-Do List Manager written in pure Python. This project is built using only Python's standard library, adhering to PEP 8 standards, utilizing type hints, and demonstrating high-quality software design patterns. Developed as part of the CodSoft Python Internship project.

---

## Table of Contents
1. [Project Overview](#project-overview)
2. [Key Features](#key-features)
3. [Project Architecture](#project-architecture)
4. [Standard Library Modules Used](#standard-library-modules-used)
5. [How to Run](#how-to-run)
6. [Application Workflow](#application-workflow)
7. [Example Output](#example-output)
8. [Interview Walkthrough & Design Decisions](#interview-walkthrough--design-decisions)
9. [Future Improvements](#future-improvements)

---

## Project Overview

The **To-Do List Manager** is a menu-driven terminal application designed to streamline daily productivity. It enables users to create, manage, update, filter, analyze, and delete tasks in an intuitive, crash-proof command-line interface. 

Rather than satisfying only the bare minimum requirements, this application implements robust input validation, case-insensitive duplicate checking, text wrapping for long entries, search filtering, and rich status statistics.

---

## Key Features

- **🛡️ Crash-Proof Safe Input**: Implements global handling for termination signals (`Ctrl+C` / `Ctrl+D`) and input stream disruptions to prevent ugly stack trace displays.
- **🏷️ Automated Unique IDs**: Automatically generates sequential, positive integer IDs for all tasks.
- **🔍 Advanced Search Filtering**: Filter tasks by title keywords (case-insensitive partial matching), priority level, or task status.
- **📊 Productivity Statistics**: Generate real-time reports on pending/completed tasks, completion ratios, and priority distribution.
- **✍️ Non-Destructive Editing**: Edit task titles, descriptions, and priorities while preserving initial creation dates. Enter empty inputs to keep original values.
- **🗑️ Safe Deletion & Mass Clearing**: Includes confirmation prompts before deleting individual tasks or wiping the entire task registry.
- **📋 Auto-wrapping Tables**: Renders clean, tabular views with auto-wrapped text for long titles or descriptions using Python's native formatting systems.

---

## Project Architecture

The program follows a modular architecture where the user interface, business logic, and safety filters are separated into independent, single-purpose functions.

```
ToDoList/
│
├── todo_app.py      # Executable script containing main application loop and helper functions
└── README.md        # Comprehensive documentation (this file)
```

### Modular Decomposition of `todo_app.py`:

- **State Management**:
  - `task_list`: Master in-memory database represented as a `List[Dict[str, Any]]`.
- **UI & Presentation**:
  - `display_banner()`: Renders the welcome visual header.
  - `display_menu()`: Renders the standard numbered option menu.
  - `view_tasks()`: Formats and displays the table of tasks.
  - `display_statistics()`: Computes and renders task list metrics.
- **Task Business Logic**:
  - `generate_task_id()`: Generates incremental IDs safely.
  - `add_task()`: Handles task creation, name validation, and duplication checking.
  - `mark_completed()`: Updates task status and stores the completion date.
  - `edit_task()`: Modifies task parameters without resetting the creation date.
  - `delete_task()`: Removes specific tasks after verification.
  - `clear_all_tasks()`: Clears the entire list after verification.
  - `search_tasks()`: Filters tasks dynamically based on user criteria.
- **Input Validation**:
  - `safe_input()`: The primary entry point for console input, catching `KeyboardInterrupt` and `EOFError`.
  - `get_valid_priority()`: Validates priority constraints (High, Medium, Low).
  - `get_valid_task_id()`: Assures input task ID exists and is a valid positive integer.

---

## Standard Library Modules Used

No external dependencies are required to run this project. It is built strictly on:
1. **`sys`**: Used to exit the program cleanly when interruption signals are captured.
2. **`datetime`**: Captures exact task creation and completion timestamps (`YYYY-MM-DD`).
3. **`textwrap`**: Wraps long titles or descriptions cleanly within the console table cells to prevent UI distortion.
4. **`typing`**: Ensures static type safety (`List`, `Dict`, `Optional`, `Any`) to improve readability and IDE autocomplete.

---

## How to Run

Ensure you have Python 3.6 or higher installed on your system.

1. Navigate to the project folder:
   ```bash
   cd ToDoList
   ```
2. Run the application:
   ```bash
   python todo_app.py
   ```

---

## Application Workflow

```mermaid
flowchart TD
    Start([Start Application]) --> Banner[Display Welcome Banner]
    Banner --> Menu[Display Main Menu Options]
    Menu --> Input{Get Option Choice 1-9}
    
    Input -->|1| View[View Tasks Table] --> Menu
    Input -->|2| Add[Add New Task & Priority] --> Menu
    Input -->|3| Comp[Mark Task Completed & Set Date] --> Menu
    Input -->|4| Edit[Edit Task Title/Priority/Desc] --> Menu
    Input -->|5| Del[Delete Task with Confirmation] --> Menu
    Input -->|6| Search[Search by Title/Priority/Status] --> Menu
    Input -->|7| Stats[Display Stats & Completion Percentage] --> Menu
    Input -->|8| Clear[Clear Registry with Confirmation] --> Menu
    Input -->|9| Exit([Exit & Show Goodbye Message])
    
    Input -->|Other / Empty| Err[Display Invalid Option Error] --> Menu
```

---

## Example Output

### Main Menu and View Tasks:
```
============================================================
                     TO-DO LIST MANAGER
============================================================

[ Main Menu ]
1. View Tasks
2. Add New Task
3. Mark Task as Completed
4. Edit Task
5. Delete Task
6. Search Tasks
7. View Statistics
8. Clear All Tasks
9. Exit
------------------------------
Enter your choice (1-9): 1

----------------------------------------------------------------------
| ID   | Title                     | Priority   | Status     | Created      |
----------------------------------------------------------------------
| 1    | Complete Python Project   | High       | Pending    | 2026-07-04   |
| 2    | Prepare Interview Notes   | Medium     | Pending    | 2026-07-04   |
----------------------------------------------------------------------
Total Tasks: 2
```

### Statistics View:
```
==================================
        TASK STATISTICS
==================================
Total Tasks           : 2
Completed Tasks       : 1
Pending Tasks         : 1
Completion Percentage : 50.00%
High Priority Tasks   : 1
Medium Priority Tasks : 1
Low Priority Tasks    : 0
==================================
```

---

## Interview Walkthrough & Design Decisions

Below are the architectural answers to explain to your interviewer during the internship presentation:

### 1. Why Dictionaries for Task Storage?
A dictionary (`dict`) allows us to represent structured task entities with key-value pairs (`id`, `title`, `priority`, etc.). Using dictionary keys provides high readability (e.g., `task["title"]` is self-documenting) and flexibility to add metadata fields without disrupting the underlying array structures.

### 2. Time and Space Complexities
- **Add Task**: $O(N)$ time complexity due to the duplicate check that compares the new title against all $N$ existing task titles. If uniqueness were not required, it would be $O(1)$. Space complexity is $O(1)$ auxiliary.
- **Mark Completed / Delete**: $O(N)$ worst-case search to find the matching Task ID in the list, then $O(1)$ to update or $O(N)$ to remove from the array.
- **Search**: $O(N)$ time complexity since we iterate through the list of tasks to filter matches.
- **Overall Space Complexity**: $O(N)$ to store $N$ tasks in memory.

### 3. State Management Strategy
The application stores state inside an in-memory Python list of dictionaries located inside the `main()` function context. This state is passed as a reference parameters (`tasks: List[Task]`) into operational sub-functions. Passing state explicitly avoids the anti-pattern of global variables, making the code testable, maintainable, and modular.

---

## Future Improvements
1. **Data Persistence**: Incorporate JSON serialization (`json` library) or a lightweight local database (`sqlite3`) to save and load tasks between app launches.
2. **Sort Feature**: Allow sorting tasks by priority or creation date.
3. **Due Dates**: Add a `due_date` field and notify users of overdue tasks.
