class Student:
    def GetStudent(self):
        self.__rollno = input("Enter Rollno: ")
        self.__name = input("Enter name: ")
    
    def GetMarks(self):
        self.__p = input("Enter Physics Marks: ")
        self.__c = input("Enter Chemistry Marks: ")
        self.__m = input("Enter Maths Marks: ")

    def ShowStudent(self):
        print(self.__name, self.__rollno, self.__p, self.__c, self.__m)

S1 = Student()
S1.GetStudent() #admin
S1.GetMarks() #faculty
S1.ShowStudent()