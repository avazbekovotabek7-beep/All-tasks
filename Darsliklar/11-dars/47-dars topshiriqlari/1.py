import os
import json
os.system("cls")


tasks = []

os.chdir(os.path.dirname(os.path.abspath(__file__)))
def save_tasks():
    with open("task.json", "w") as fd:
        json.dump(tasks, fd, indent=4)


def load_tasks():
    global tasks
    try:
        with open("task.json", "r") as fd:
            tasks = json.load(fd)
    except:
        tasks = []


def add_task():

    task_id1 = input("ID kiriting: ")
    vazifa = input("Vazifani kiriting: ")
    tasks.append({"id": task_id1, "vazifa": vazifa})
    save_tasks()

def delete_task():
    task_id = input("O'chiriladigan ID: ")
    for d in range(len(tasks)):
        if tasks[d]["id"] == task_id:
            del tasks[d]
            save_tasks()
            print("O'chirildi!")
            break
    else:
        print("Bunday ID topilmadi")


def edit_task():
    task_id = input("O'zgartiriladigan ID: ")
    yangi_vazifa = input("Yangi vazifa: ")
    for i in range(len(tasks)):
        if tasks[i]["id"] == task_id:
            tasks[i]["vazifa"] = yangi_vazifa
            print("Vazifa o'zgartirildi")
            break
    else:
        print("Bunday ID topilmadi")


def show_tasks():
    for task in tasks:
        print(f"ID: {task['id']}, Vazifa: {task['vazifa']}")


load_tasks()

while True:
    print("##------#####------##")
    print("1.Vazifa qo'shish\n2.Vazifa o'chirish\n3.Vazifani o'zgartish\n4.Vazifalarni ko'rish\n5.Dasturdan chiqish")
    box = input("Tanlovingizni  kiriting: ")
    if box == "1":
        add_task()
        os.system("cls")
    elif box == "2":
        delete_task()
        os.system("cls")
    elif box == "3":
        edit_task()
        os.system("cls")
    elif box == "4":
        show_tasks()
    elif box == "5":
        break
    else:
        print("Noto'g'ri tanlov")
 