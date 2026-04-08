# class student:
#     name="karan"
# s1=student()
# print(s1.name)


# class car:
#  color="blue"
#  brand="Hundai"
# car1=car()
# print(car1.color)
# print(car1.brand)

# car2=car()
# print(car2.color)
# print(car2.brand)

#constructor
# class student:
#     def __init__( self,Name,marks):
#        self.Name=Name
#        self.marks=marks
#        print("Adding new students in Database")


# s1=student("karan",99)
# print(s1.Name, s1.marks)

# s2=student("Ram", 56)
# print(s2.Name,s2.marks)

# class car:
#     def __init__(self):
#      self.acc = False
#      self.brk = False
#      self.clutch = False

#     def start(self):
#      self.acc = True
#      self.brk = True
#      self.clutch = True
#      print("car started...")
# car1 = car()
# car1.start()



#### Delete keyword
class student:
    def __init__(self, name):
        self.name=name
s1=student("suraj")
print(s1.name)
del s1
print(s1.name)

#Abstraction 
class Account:
    def __init__(self, acc, password):
        self.acc=acc
        self.__password= password
    def reset_pass(self):
        print(self.__password)

acc1= Account("123","suraj")
print(acc1.acc)
print(acc1. reset_pass())

  ## Inheritance:  one class derives the properties & method of another class.
## single inheritance
class car:
    @staticmethod
    def start():
        print("car started")
    @staticmethod
    def stop():
        print("car stopped")

class Toyata(car):
    def __init__(self,name):
        self.name=name

car1=Toyata("FOrtuner")
car2=Toyata("landcruiser")
print(car1.start())


#multilevel inheritance
class car:
    @staticmethod
    def start():
        print("car started")
    @staticmethod
    def stop():
        print("car stopped")

class Toyata(car):
    def __init__(self,brand):
        self.brand=brand

class fortuner(Toyata):
    def __init__(self, type):
        self.type= type

car1=fortuner("Diesel")
print(car1.type)
car1.start()

## Multiple inheritance

class A:
    varA="welcome to class A"
class B:
    varB="welcome to class B"
class C(A,B):
    varC="welcome to class C"
c1=C()
print(c1.varC)
print(c1.varA)
print(c1.varB)


## super method
class car:
    def __init__(self,type):
        self.type=type

    @staticmethod
    def start():
        print("car started")
    @staticmethod
    def stop():
        print("car stopped")

class Toyata(car):
    def __init__(self,name,type):
        self.name=name
        super().__init__(type)
        super().start()

car1=Toyata("FOrtuner","Diesel")

print(car1.type)


#polymorphism
class complex:
    def __init__(self,real,img):
        self.real=real
        self.img=img
    def shownumber(self):
        print(self.real,"i+", self.img,"j")

    def __add__(self,num2):
        newreal=self.real+num2.real
        newimg=self.img+num2.img
        return complex(newreal,newimg)

num1=complex(1,3)
num1.shownumber()

num2=complex(6,8)
num2.shownumber()

num3=num1+num2
num3.shownumber()