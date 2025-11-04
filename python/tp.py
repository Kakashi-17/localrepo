# # creating class 
# class Student:
#     name = "reyna Yadav"
#     age = 12

# #creating object
# s1 = Student()
# print(s1.name,s1.age)

def select_option(options, prompt):
    """Generic function to select an option from a list."""
    print(f"\nSelect {prompt}:")
    for i, option in enumerate(options, start=1):
        print(f"{i}. {option}")

    while True:
        try:
            choice = int(input(f"Enter your choice (1-{len(options)}): "))
            if 1 <= choice <= len(options):
                return options[choice - 1]
            else:
                print(f"Invalid choice! Please select between 1 and {len(options)}.")
        except ValueError:
            print(f"Please enter a valid number (1-{len(options)}).")


class Student:
    def __init__(self, name, age, cls, sem):
        self.name = name
        self.age = age
        self.cls = cls
        self.sem = sem

    def show_Details(self):
        print("\n----- Student Details -----")
        print("Student name is :", self.name)
        print("Student age is :", self.age)
        print("Student course name is :", self.cls)
        print("Student semester is :", self.sem)
        print("--" * 30)



n = input("Enter your name : ")
a = int(input("Enter your age : "))

courses = ["BSc (CS)", "BSc (IT)", "BSc (BAF)", "BSc (BMS)"]
semesters = ["Sem I", "Sem II", "Sem III", "Sem IV", "Sem V", "Sem VI"]


c = select_option(courses, "a course")
s = select_option(semesters, "a semester")

student1 = Student(n, a, c, s)

student1.show_Details()
