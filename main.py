"""Mini task manager built with LangGraph."""

from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class Task(TypedDict):
    title: str
    done: bool


class AppState(TypedDict):
    tasks: list[Task]
    action: str
    title: str
    task_number: int
    message: str


def manage_task(state: AppState) -> AppState:
    """Apply an action to the state and prepare a response message."""
    tasks = [task.copy() for task in state["tasks"]]
    action = state["action"]
    message = "Unknown action."

    if action == "add":
        title = state["title"].strip()
        if title:
            tasks.append({"title": title, "done": False})
            message = f'Task added: "{title}".'
        else:
            message = "The title cannot be empty."
    elif action == "complete":
        number = state["task_number"]
        if 1 <= number <= len(tasks):
            tasks[number - 1]["done"] = True
            message = f'Task {number} completed: "{tasks[number - 1]["title"]}".'
        else:
            message = "That task number does not exist."
    elif action == "list":
        message = "List updated."

    return {**state, "tasks": tasks, "message": message}


builder = StateGraph(AppState)
builder.add_node("manage_task", manage_task)
builder.add_edge(START, "manage_task")
builder.add_edge("manage_task", END)
task_graph = builder.compile()


def show_tasks(tasks: list[Task]) -> None:
    if not tasks:
        print("You don't have any tasks yet.")
        return

    print("\nYour tasks:")
    for number, task in enumerate(tasks, start=1):
        status = "✓" if task["done"] else " "
        print(f"  {number}. [{status}] {task['title']}")


def main() -> None:
    tasks: list[Task] = []
    print("Mini Task Manager with LangGraph")

    while True:
        print("\n[a] Add  [l] List  [c] Complete  [q] Quit")
        choice = input("> ").strip().lower()

        if choice == "q":
            print("Goodbye!")
            break
        if choice == "a":
            action = "add"
            title = input("What task would you like to add? ")
            task_number = 0
        elif choice == "l":
            action, title, task_number = "list", "", 0
        elif choice == "c":
            show_tasks(tasks)
            action, title = "complete", ""
            try:
                task_number = int(input("Task number to complete: "))
            except ValueError:
                print("Enter a valid number.")
                continue
        else:
            print("Choose a, l, c, or q.")
            continue

        result = task_graph.invoke(
            {
                "tasks": tasks,
                "action": action,
                "title": title,
                "task_number": task_number,
                "message": "",
            }
        )
        tasks = result["tasks"]
        print(result["message"])
        if action == "list":
            show_tasks(tasks)


if __name__ == "__main__":
    main()
