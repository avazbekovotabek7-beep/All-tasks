import os
import mysql.connector
import json
os.system("cls")

db = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password ="otabek",
    database = "todo"
    
)

cursor = db.cursor()

os.chdir(os.path.dirname(os.path.abspath(__file__)))

def save_tasks():
    cursor.execute("SELECT id, vazifa FROM tasks")
    tasks = [{"id": i, "vazifa": v} for i, v in cursor.fetchall()]
    with open("task.json", "w") as fd:
        json.dump(tasks, fd, indent=4)

def add_task():
    vazifa = input("Vazifani kiriting: ")
    cursor.execute("INSERT INTO tasks (vazifa) VALUES (%s)", (vazifa,))
    db.commit()
    save_tasks()

def delete_task():
    task_id = input("O'chiriladigan ID: ")
    cursor.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
    db.commit()
    print("O'chirildi!" if cursor.rowcount else "Bunday ID topilmadi")
    save_tasks()


def edit_task():
    task_id = input("O'zgartitriladigan ID: ")
    new = input("Yangi vazifa: ")
    cursor.execute("UPDATE tasks SET vazifa = %s WHERE id = %s", (new, task_id))
    db.commit()
    print("Vazifa o'zgartirildi" if cursor.rowcount else "ID topilmadi")
    save_tasks()


def show_tasks():
    cursor.execute("SELECT id, vazifa FROM tasks")
    for task_id, vazifa in cursor.fetchall():
        print(f"ID: {task_id}, Vazifa: {vazifa}")


os.system("cls")

while True:
    print("##------#####------##")
    print("1.Vazifa qo'shish\n2.Vazifa o'chirish\n3.Vazifani o'zgartish\n4.Vazifalarni ko'rish\n5.Dasturdan chiqish")
    box = input("Tanlovingizni  kiriting: ")
    if box == "1":
        add_task()
        
    elif box == "2":
        delete_task()
        
    elif box == "3":
        edit_task()
        
    elif box == "4":
        show_tasks()
    elif box == "5":
        print("##------#####------##\nDasturdan chiqildi")
        break
    else:
        print("Noto'g'ri tanlov")
 
 
cursor.close()
db.close() 