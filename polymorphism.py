# class dog:
#     def move(self):
#         print("Legs")
# class birds:
#     def move(self):
#         print("wingd")
# class fish:
#     def move(self):
#         print("Paws")
# d1=dog()
# b1=birds()
# f1=fish()

# d1.move()
# b1.move()
# f1.move()

##Encapsulation
#data hiding
class login:
    __username=None
    __password=None
    
    def get_info(self, username, password):
        self.__username= username
        self.__password=password
    def __show(self):
        print(f"username:{self.__username} password:{self.__password}")
    def display(self):
        return self.__show()
l1=login()
l1.get_info("Ram", "1234")
l1.dispaly()


#todo
# create a class account, attribute:username, Acc_NUmber, Acc_balance, methods: constructor, show(),
#Acc_Number, Acc_balance, Show() must be private

## Abstraction
class car:
    def __init__(self):
     self.acc = False
     self.brk = False
     self.clutch = False

    def start(self):
     self.acc = True
     self.brk = True
     self.clutch = True
     print("car started...")
car1 = car()
car1.start()
