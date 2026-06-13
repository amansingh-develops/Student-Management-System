import json
from abc import ABC,abstractmethod
from pathlib import Path

database="school_data.json"
data = {"students" : [] , "teachers" : []}

if Path(database).exists():
    with open (database,'r') as f:
        content = f.read()
        if content:
            data = json.loads(content)

def save():
    with open (database,'w') as f:
        json.dump(data,f,indent=4)

class person(ABC):

    @abstractmethod
    def get_roles(self):
        pass

    @abstractmethod
    def register(self):
        pass

    @abstractmethod
    def show_details(self):
        pass

    @staticmethod
    def validate_email(email):
        if "@" in email and "." in email:
            return True
        else:
            return False
        


class student(person):

    def get_roles(self):
        return student
    
    def register(self):
        student_name= input("Enter Student's Full Name: ")
        student_roll_no = input("Enter Student's Roll Number : ")
        student_age = int(input("Enter Student's Age: "))
        student_email = input("Enter Student's Email address : ")


        #checking email validation
        if not person.validate_email(student_email):
            print("Enter Valid Email address !")
            return
        
        #checking whether roll number is already taken
        for i in data['students']:
            if i['roll_no'] == student_roll_no:
                print("student already exists !")
                return
            
        data ['students'].append({
            'name' : student_name,
            'age' : student_age,
            'email' : student_email,
            'roll_no' : student_roll_no,
            'grades' : {}
        })
        save()
        print(f"Student {student_name} registered Succesfully")
    
    def show_details(self):
        roll_no = input("Enter roll no of the Student: ")
        flag = False
        for s in data['students']:
            if s['roll_no'] == roll_no:
                flag = True
                print("Student Found here are his/her Details: - ")
                grades = s['grades']
                avg = sum(s['grades'].values() )/ len(grades) if grades else 0
                print(f"Grades are :- \n {grades}")
                print(f"Average of the Marks Are - {avg:.1f}")
                print("Student info -")
                print(f"Name: {s['name']}")
                print(f"Age: {s['age']}")
                print(f"email: {s['email']}")
                return
            break
        if flag is not True:
            print("Student Not Found! ")

    def add_grades(self):
        roll_no = input ("Enter roll number of student: ")
        flag = False
        for i in data['students']:
            if i ['roll_no'] == roll_no:
                flag = True
                s=0
                while True:
                    if s==5:
                        save()
                        print("Maximum Of 5 subjects Added Succesfully ")
                        break

                    subject = input ("Enter Subject name or type [done] to end adding grades: ")
                    if subject.lower() == "done":
                        save()
                        print("Grades added Succesfully! ")
                        break
                    else:
                        marks = float (input (f"Enter Marks of {subject}: "))
                        i['grades'][subject] = marks
                        s+=1
                break
        if flag is not True:
            print("Student Does not exists! ")

        

class teacher(person):

    def get_roles(self):
        return teacher
    
    def register(self):
        teacher_name= input("Enter teacher's Full Name: ")
        teacher_id_no = input("Enter teacher's ID Number : ")
        subject = input("Enter subject: ")
        teacher_age = int(input("Enter teacher's Age: "))
        teacher_email = input("Enter teacher's Email address : ")


        #checking email validation
        if not person.validate_email(teacher_email):
            print("Enter Valid Email address !")
            return
        
        #checking whether roll number is already taken
        for i in data['teachers']:
            if i['id_no'] == teacher_id_no:
                print("teacher already exists !")
                return
            
        data ['teachers'].append({
            'name' : teacher_name,
            'age' : teacher_age,
            'subject' : subject,
            'email' : teacher_email,
            'id_no' : teacher_id_no,

        })
        save()
        print(f"Teacher {teacher_name} registered Succesfully")
    
    def show_details(self):
        id_no = input("Enter ID no of the teacher: ")
        flag = False
        for s in data['teachers']:
            if s['id_no'] == id_no:
                flag = True
                print("Teacher Found , here are his/her Details: - ")
                print("teacher info -")
                print(f"Name: {s['name']}")
                print(f"email: {s['email']}")
                print(f"Age: {s['age']}")
                print(f"Subject: {s['subject']}")
                return
            break
        if flag is not True:
            print("teacher Not Found! ")
        
stud = student()
teach = teacher()

print("Press 1 to Register a Student")
print("Press 2 to Register a Teacher")
print("Press 3 to add Student's Grades")
print("Press 4 to to show Student's Details")
print("Press 5 to to show Teacher's Details")

choice = int (input("Enter your choice [1-5] - "))
if choice == 1:
    stud.register()

elif choice == 2:
    teach.register()

elif choice == 3:
    stud.add_grades()

elif choice == 4:
    stud.show_details()

elif choice == 5:
    teach.show_details()

