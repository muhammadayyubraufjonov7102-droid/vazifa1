# Bir Car nomli sinf yarating.
# Sinf quyidagi atributlarga ega bo‘lsin: brand, model, year, va mileage (bosib o‘tilgan masofa).
# Sinfga drive() metodi qo‘shing, bu metodga masofa uzatiladi va u mileage ga qo‘shiladi.
# Sinfga car_age() metodi qo‘shing, bu metod avtomobil yoshini hisoblaydi (hozirgi yildan chiqarilgan yilni ayirib).

cars=[]

import datetime

class Car:

    def __init__(self, brand, model, year, mileage):
        
        self.brand=brand

        self.model=model

        self.year=year

        self.mileage=mileage if mileage is not None else []

        cars.append(self)

    def drive(self, km):

        self.mileage+=km

    def car_age(self):

        age=datetime.datetime.now().year-self.year

        return age
car=Car( "Mercedes-Benz AMG®", "GT 63", 2020, 110 )
car.drive(100)
print(car.mileage)
print(car.car_age())


    


    