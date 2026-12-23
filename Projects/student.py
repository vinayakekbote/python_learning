class Student :
    name = ""
    age = 0
    course = ""

    def __init__(self) :
        self.name = "Vinayak"
        self.age = 24
        self.course = "CSE"

    def student_details(self) :
        print("Student name : ", self.name)
        print("Student age : ", self.age)
        print("Student course : ", self.course)

obj = Student()
obj.student_details()
    
        
