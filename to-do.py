import json 
import os
import argparse
from datetime import datetime

#File to store tasks
TASKS_FILE = "tasks.json"

#Load tasks from File
def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, 'r') as f:
            return json.load(f)
    return []

#Save tasks to file
def save_tasks(tasks):
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)
    
#Add tasks
def add_task(task_desc):
    tasks = load_tasks()
    task = {"id": len(tasks) + 1,
            "task" : task_desc, 
            "done": False,
            "created_at" : datetime.now().strftime("%Y-%m-%d , %H:%M:%S")}
    tasks.append(task)
    save_tasks(tasks)
    print(f"✅ Added : {task_desc} (at {task['created_at']})")
    
#List Tasks
def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("📂 No tasks yet!")
        return
    
    #Group by Date
    tasks_by_date = {}
    for task in tasks:
        date = task['created_at'].split(" ")[0]
        if date not in tasks_by_date:
            tasks_by_date[date] = []
        tasks_by_date[date].append(task)
    
    #Print in Grouped
    for date, task_list in tasks_by_date.items():
        print(f"\n 📅  {date}")
        for task in task_list:
            status = "✅" if task['done'] else "❌"
            print(f" {task['id']}. {task['task']} [{status}] (added {task['created_at']})")
        
#Mark Task as Done
def mark_done(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task['id'] == task_id:
            task['done'] = True
            save_tasks(tasks)
            print(f"🎉 Task {task_id} marked as done!")
            return
    print(f"⚠️ No task with id: {task_id}")
    
    
#Mark as not Done
def mark_notdone(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task['id'] == task_id:
            task['done'] = False
            save_tasks(tasks)
            print(f"🎉 Task {task_id} marked as Not done!")
            return
    print(f"⚠️ No task with id: {task_id}")


#Remove a task
def remove_task(task_id):
    tasks = load_tasks()
    
    
    # if not tasks['id'] == task_id:
    #     print(f"No such task exists with id: {task_id}")

    new_tasks = [t for t in tasks if t["id"] != task_id]
    
    if len(tasks) == len(new_tasks):
        print(f"⚠️  No task with id : {task_id}")
        return
    
    save_tasks(new_tasks)
    print(f"🗑️  Removed task {task_id}")

#Main Cli handler
def main():
    parser = argparse.ArgumentParser(description="Simple To-DO CLI Manager")
    
    subparsers = parser.add_subparsers(dest="command")
    
    #Add Command
    add_parser = subparsers.add_parser("add", help="Add a new Task")
    add_parser.add_argument("task", type=str, help="Task Description")
    
    #List Command
    subparsers.add_parser("list", help="List all the tasks")
    
    #Done Command
    done_parser = subparsers.add_parser("done", help="Mark Task as Done")
    done_parser.add_argument("id", type=int, help="Task ID")
    
    #Not-Done Command
    notdone_parser = subparsers.add_parser("not-done", help="Mark Task as Not-Done")
    notdone_parser.add_argument("id", type=int, help="Task ID")
    
    #Remove Command
    remove_parser = subparsers.add_parser("remove", help="Remove a Task")
    remove_parser.add_argument("id", type=int, help="Task ID")
    
    
    args = parser.parse_args()
    
    if args.command == "add":
        add_task(args.task)
    elif args.command == "list":
        list_tasks()
    elif args.command == "done":
        mark_done(args.id)
    elif args.command == "not-done":
        mark_notdone(args.id)
    elif args.command == "remove":
        remove_task(args.id)
    else:
        parser.print_help()
        
if __name__ == "__main__":
    main()
    
    
    