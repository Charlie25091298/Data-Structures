class Student():
    def __init__(self,name,age,gender):
        self.name = str(name)
        self.age = int(age)
        self.gender = str(gender)
    def print_data(self):
        print(self.name)
        print(self.age)
        print(self.gender)

class Car(Student):
    def __init__(self,color,year,brand,name,age,gender):
        super().__init__(name,age,gender)
        self.color = color
        self.age = year
        self.brand = brand
    def print_data(self):
        super().print_data()
        print(self.color)
        print(self.age)
        print(self.brand)
        




charlie = Student("Charlie",16,"Male")
charlie.print_data()
car = Car("Red",2008,"Mercedes","Charlie",16,"Male")
car.print_data()

        
