
FILE= "tasks.txt"
def load_tasks():
    try:
        with open(FILE, encoding="utf-8") as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return []
def save_tasks(tasks):
    with open(FILE, "w", encoding="utf-8") as f:
        for task in tasks:
            f.write(task + "\n")
def show_tasks(tasks):
    if not tasks:
        print("no tasks available ")
    for number ,task in enumerate(tasks,start=1):
        print(f"{number}-{task}")
def add_task(tasks):
    task=input("New task: ").strip()
    if task:
        tasks.append(task)
        save_tasks(tasks)
def delete_task(tasks):
    show_tasks(tasks)
    if not tasks:
        return
    try:
        number=int(input("enter the number to delete: "))
        if number<1 :
            raise IndexError
        removed = tasks.pop(number-1)
        save_tasks(tasks)
        print(f"Deleted : {removed}")
    except (ValueError , IndexError):
        print("Invalid number")
def main():
    tasks=load_tasks()
    while True:
        print("\n1.view 2.add 3.delete 4.quit")
        choice = input("choose: ").strip()
        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            break
        else:
            print("Pick 1-4.")

if __name__ == "__main__":
    main()


    
    
