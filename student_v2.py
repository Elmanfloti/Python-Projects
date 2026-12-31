class Student:
    def __init__(self, name, grade):
        self.name=name
        self.grade=grade
    def status(self):
        if self.grade >= 50:
            return "passed"
        else:
            return"failed"

        
def save(students):
    with open("students.txt", "w") as file :
        for s in students:
            file.write(f"{s.name} : {s.grade}\n")

def load():
    students_list = []
    try:
        with open("students.txt", "r") as file:
            for line in file:
                parts = line.strip().split(" : ")
                name = parts[0]
                grade = int(parts[1])
                students_list.append(Student(name, grade))
    except FileNotFoundError:
        pass
    return students_list

students = load()
def add_student(students):
    student_name=input("what is your student name: ")
    while True:
        try:
            student_grade=int(input("how much did he get: "))
            if student_grade >= 0 and  student_grade <=100 :
                new_student=Student(student_name, student_grade)
                students.append(new_student)   
                break
            else: 
                print("the grade should be between 0 and 100")  
        except ValueError:
            print("the grade should be a number")
            

def show_all(students):
    for s in students:
        print(f"{s.name} : {s.grade} he {s.status()} in the test")

def top_student(students):
    max_grade=0
    max_name=None
    if len(students) ==0:
        return "no names yet"
    for s in students:
        if s.grade > max_grade :
           max_grade=s.grade
           max_name=s.name
    return  f"{max_name} got the best grade: {max_grade}"

def average_student (students):
    aver=0
    for s in students:
        aver= aver + s.grade
    try:
        aver_grade=aver / len(students)
        return f"the average grades are {aver_grade}"
    except ZeroDivisionError:
        return "no students yet"

def stats(students):
    student_stats={"passed": 0, "failed": 0}
    for s in students:
        student_stats[s.status()]= student_stats[s.status()] + 1
    return student_stats


while True:
    menu = [
        {"1": "add a student"},
        {"2": "show all students"},
        {"3": "show the top student"},
        {"4": "show the average grade"},
        {"5": "show stats"},
        {"6": "save students"},
        {"7": "quit"}
    ]
    for m in menu:
        print(m)
    try:
        per_choice=int(input("you want to: "))
        if per_choice == 1:
            add_student(students)
        elif per_choice == 2:
            show_all(students)
        elif per_choice == 3:
            print(top_student(students))
        elif per_choice == 4:
            print(average_student(students))
        elif per_choice == 5:
            print(stats(students))
        elif per_choice == 6:
            save(students)
        elif per_choice == 7:
            break
        else:
            print("invalid choice")
    except ValueError:
        print("Please enter a number")


