class Student:
    
    def GetStudent(self): #self is an object which holds the reference of an object which calls the member function
        self.name = input("Enter your name: ")
        self.rollno = input("Enter roll number: ")
        self.p = input("Enter physics marks: ")
        self.c = input("Enter chemistry marks: ")
        self.m = input("Enter maths marks: ")
    
    def ShowStudent(self):
        print(self.rollno, self.name, self.p, self.c, self.m)
        

S1 = Student()
S1.GetStudent()
S1.ShowStudent()