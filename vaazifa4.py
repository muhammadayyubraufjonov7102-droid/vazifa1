# Course sinfini yarating:
# Atributlari: course_name, teacher_name, va students (bo‘sh ro‘yxat).
# add_student(student_name) metodi – talabani kursga qo‘shadi.
# remove_student(student_name) metodi – talabani kursdan o‘chiradi.
# list_students() metodi – barcha talabalarning ro‘yxatini chiqaradi.
list_course=[]

class Course:

    def __init__(self, course_name, teacher_name, students ):
        self.course_name=course_name
        self.teacher_name=teacher_name
        self.students=students if students is not None else []
        list_course.append(self.students)

    def add_student(self, student_name):
        self.students.append(student_name)
        print(f"{student_name} o'qishga qo'shildi yangilangan talabalar ro'yxati: {self.students}")


    def remove_student(self, student_name):
        self.students.remove(student_name)
        print(f"{student_name} o'qishdan haydaldi qolgan talabalr: {self.students}")


    def list_students(self):
        return f"talabalar royhati: {self.students}"
            

c=Course("Python Dasturlash ","A'zamjon",[])
c.add_student("Muhammadayyub")
c.add_student("Muhammadali")
c.remove_student("Muhammadali")
c.list_students()
print(c.add_student)    
print(c.list_students)