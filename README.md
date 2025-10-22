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
0|Buy groceries
1|Walk the dog
0|Write monthly report
```

Format: <completed_flag>|<task_text>

- completed_flag: 0 = incomplete, 1 = complete
- task_text: the task description (no newlines)

You can also use CSV if you prefer; the app's loader accepts either format (simple, small projects).

## Quick start

Requirements

- Python 3.7+

Run locally (from project root) with your shell (bash.exe on Windows):

```bash
python main.py
```

## Typical interactive session

The program runs in the terminal and presents a small menu. Example:

```
Welcome to To-Do List (CLI)

1) Add task
2) List tasks
3) Mark task complete
4) Delete task
5) Quit

Choose an option: 1
Enter task description: Buy groceries
Task added.

Choose an option: 2
1. [ ] Buy groceries

Choose an option: 3
Enter task number to mark complete: 1
Task marked complete.

Choose an option: 5
Goodbye!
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
