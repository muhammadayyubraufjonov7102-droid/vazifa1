# Bir Student (talaba) nomli sinf yarating.
# Sinfda quyidagi atributlar bo‘lsin: name, age, va grades (ro‘yxat ko‘rinishida).
# Sinfga add_grade() metodi qo‘shing, bu metodga baho uzatiladi va uni grades ro‘yxatiga qo‘shadi.
# Sinfga average_grade() metodi qo‘shing, bu usul grades ro‘yxatidagi o‘rtacha bahoni qaytaradi.
users=[]
class Student:
    def __init__(self, name, age, grades=None ):

        self.name=name

        self.age=age

        self.grades=grades if grades is not None else []

        users.append(self)

    def add_grade(self, grade):

        self.grades.append(grade)

    def average_grade(self):

        return sum(self.grades)/len(self.grades)


    def __repr__(self):

        return f"Student(name='{self.name}', age='{self.age}', grades='{self.grades}!)"

s=Student("Abubakr", 2002, [])
s.add_grade(4)
s.add_grade(5)
s.add_grade(3)
print(s.grades)
print(s.average_grade())
print(users)

