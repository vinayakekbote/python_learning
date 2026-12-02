class Student:

    studentName = "yoyo dj sing"
    collegess = "vvp college"

    def config(self): #normal method
        print("i5, hp")

    def display(self, name, salary):
        print("name : ", name)
        print("salary : ", salary)

    @classmethod
    def college(clges): #method to get the instance variable
        print(clges.studentName)

    @staticmethod
    def college_details(): #static method
        print("this is static method")

    def instanceMethod(self):
        print(self.collegess)



com = Student()
com.config();
Student.config(com)

com.display("Vinayak", 100000)
com.college()
Student.college_details()
com.instanceMethod()