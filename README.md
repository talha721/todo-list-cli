# To-Do List (Command Line Version) ✨

Lightweight command-line to-do list app for adding, viewing, deleting, and marking tasks complete.

## Goal

- Add, view, delete, and mark tasks complete from the command line.
- Persist tasks to a plain text file so they remain after the program closes.

## Key concepts

- Lists & loops (in-memory task list while program runs)
- File read/write (.txt or .csv) for persistent storage
- Simple text-based UI (prompts & commands)

## Features

- Create / add new tasks
- List all tasks with status (complete / incomplete)
- Mark tasks as complete
- Delete tasks
- Save and load tasks from a text file so data persists between runs

## Storage format

By default the app saves tasks in a simple text file (tasks.txt). Each line contains one task and basic fields separated by a delimiter (pipe |) for readability. Example line:

```
1|Buy groceries|0
2|Walk the dog|1
3|Write monthly report|0
```

Format: `id|task_text|completed_flag`

- `id`: unique task identifier (integer)
- `task_text`: the task description (no newlines)
- `completed_flag`: 0 = incomplete, 1 = complete

The app automatically creates the file if it doesn't exist and handles all read/write operations.

## Quick start

Requirements

- Python 3.7+

Run locally (from project root) with your shell (bash.exe on Windows):

```bash
python main.py
```

## Typical interactive session

The program runs in the terminal and presents a menu. Example:

```
========================================
  Welcome to To-Do List CLI! ✨
========================================
Tasks loaded from: tasks.txt

========================================
           TO-DO LIST MENU
========================================
1. 📋 View All Tasks
2. ➕ Add New Task
3. ✓  Mark Task as Complete
4. 🗑️  Delete Task
5. 🚪 Exit
========================================

Select your choice (1-5): 2

Enter task description: Buy groceries
✓ Task added successfully with ID: 1

Select your choice (1-5): 1

============================================================
📋 YOUR TO-DO LIST
============================================================
  1. [✗] Buy groceries                              [TODO]
============================================================
Total tasks: 1 | Completed: 0 | Pending: 1
============================================================

Select your choice (1-5): 3

Enter task ID to mark complete: 1
✓ Task 1 marked as complete!

Select your choice (1-5): 5

========================================
  Thanks for using To-Do List CLI!
  All tasks saved. Goodbye! 👋
========================================
```

## Files

- `main.py` — program entry point and CLI logic
- `tasks.txt` — default storage file created after first save (not committed to repo)

## Notes & tips

- Keep `tasks.txt` in the project folder or configure a path in the code if you want it in a different location.
- The simple pipe-delimited format makes the file easy to edit by hand and easy to parse from Python.
- If you expect commas in task text, prefer the pipe-delimited format or a proper CSV writer/reader.

## Contributing

Feel free to open issues or submit PRs. Small ideas:

- Add command-line arguments for non-interactive usage (e.g., `--add`, `--list`)
- Use `csv` module for robust CSV support
- Add tests for file load/save behavior

## License

This project is unlicensed by default. Add a LICENSE file if you want to pick one.

## Contact / GitHub

Repo name: `todo-list-cli`

Happy tasking! ✨
