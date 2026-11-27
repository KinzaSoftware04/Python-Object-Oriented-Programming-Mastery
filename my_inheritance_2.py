class College:
    def __init__(self , college_name , college_code):
        self._college_name = college_name
        self.__college_code= college_code
    @property
    def college_code(self):
        return  self.__college_code
    def registration(self):
        return f"{ self._college_name} successfully registered."
class Teacher(College):
    def __init__(self, college_name , college_code ,teacher_name ):
        super().__init__(college_name , college_code)
        self.teacher_name =  teacher_name
    def registration(self):
        return f"{super().registration()} | Teacher: {self.teacher_name}"    
class Subject(Teacher):
    def __init__(self, college_name, college_code ,teacher_name , subject_name):
        super().__init__(college_name, college_code , teacher_name )
        self.subject_name = subject_name
    def registration(self):
            return f"{super().registration()} | Subject: {self.subject_name}"    
    def __str__(self):
        return f"{self._college_name} has {self.college_code} in which  {self.teacher_name}  teach the subject {self.subject_name}"
c1 = Subject("Mubarak Khanam School" , 1200 , "Mr.Shahid" , "English" )
print(c1.registration())
print(c1)
print(isinstance(c1 , College))
print(isinstance(c1 , Teacher))
print(issubclass(Subject , College))
print(issubclass(Subject , Teacher))
print(issubclass(College , Subject))