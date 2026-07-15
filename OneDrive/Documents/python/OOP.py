#oop 
# class Student:
#    def __init__(self, name, age, rollNo, department): #self is instance of the object
#       self.name = name
#       self.age = age
#       self.rollNo = rollNo
#       self.department = department

#    def display(self):
#       print(f"Name: {self.name}, Age: {self.age}, Rollno: {self.rollNo}, Department: {self.department}")
#    def displayName(self):
#       print(f"Name: {self.name}")

# s = Student("akshaya", 19, 6785, "csd")
# s.display()
# s.displayName()
# p = Student("seetha", 13, 6543, "ece")
# p.display()


#another example
class BankAccount:
   def __init__(self, balance = 0):
      self.balance = balance

   def withdraw(self, amount):
      if amount > self.balance:
         print("you have insufficient balance")
      else:
         print("successfull withdraw")
         self.balance -= amount

   def getBalance(self):
      print(f"your account balance is:{self.balance}")

   def deposit(self, amount):
      self.balance += amount
      print("deposited amount is:", amount)

acc = BankAccount(2000)
acc.getBalance()
acc.withdraw(1200)
acc.getBalance()
acc.deposit(2000)
acc.getBalance()


class Animal:
   def speak(self):
      print("some sound")
   def abc(self):
      print("function of parent class")

class Dog(Animal):
   def speak(self):
      print("woof")

class Cat(Animal):
   def speak(self):
      print("meow")

a = Animal()
a.speak()
a.abc()

b = Dog()
b.speak()
b.abc()

c = Cat()
c.speak()
c.abc()


class Rectangle:
   def __init__(self, height, width):
      self.height = height
      self.width = width
   def area(self):
      self.area = self.height * self.width
      print(f"Area: {self.area}")
   def perimeter(self):
      self.perimeter = 2*(self.height + self.width)
      print(f"perimeter: {self.perimeter}")


a = Rectangle(12, 13)
a.area()
a.perimeter()


class Vehicle:
   def __init__(self, wheels):
      self.wheels = wheels

   def about(self):
      print("it is a machine to move from point A to point B")

   def display(self):
      print("this is the function of vehicle class")
      
class Car(Vehicle):
   def __init__(self, wheels, brand):
      super().__init__(wheels)
      self.brand = brand

   def about(self):
      print("it is a machine to move from point A to point B")
    
   def displayCar(self):
      print("this is function of car class")

class ElectricCar(Car):
   def __init__(self, wheels, brand, battery):
      super().__init__(wheels, brand)
      self.battery = battery

   def about(self):
      print(f"it is a {self.brand} with {self.battery} car to move from point A to ponit B")

   
a =  Vehicle(4)
a.about()


b = Car(4, "toyota")
b.about()
b.display()

e = ElectricCar(4, "kia", "75kwh")
e.about()
e.display()
e.displayCar()


class Book:
   def __init__(self, Title, Author, pages):
      self.title = Title
      self.author = Author
      self.pages = pages

   def get_reading_time(self, speed):
      self.time = self.pages*speed
      return self.time
   def get_summary(self):
      return f"{self.author}, by {self.author}, pages {self.pages}"
      
   def __str__(self):
      return f"title :{self.title}, author :{self.author}"
      
   
b = Book("1984", "george orwell", 500)
reading_time = b.get_reading_time(10)
print(f"the reading time taken for book: {reading_time}")
print(b.get_summary())

c = Book("Dance of fire and ice", "George R Martin", 1600)
reading_time = c.get_reading_time(20)
print(f"the reading time taken for book: {reading_time}")
print(c.get_summary())