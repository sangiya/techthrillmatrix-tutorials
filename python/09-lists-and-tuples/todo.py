def add_task(tasks, title):
    title = title.strip()
    if not title:
        raise ValueError("title is empty")
    tasks.append((title, False))


def finish_task(tasks, number):
    if number < 1 or number > len(tasks):
        raise ValueError("no such task")
    title, done = tasks[number - 1]
    tasks[number - 1] = (title, True)


def show(tasks):
    for number, task in enumerate(tasks, 1):
        title, done = task
        mark = "x" if done else " "
        print(f"{number}. [{mark}] {title}")


if __name__ == "__main__":
    tasks = []
    add_task(tasks, "Buy milk")
    add_task(tasks, " Call Ben ")
    add_task(tasks, "Read a book")
    finish_task(tasks, 2)
    show(tasks)
