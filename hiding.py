class Account:
    
    def __init__(self, username, acc_number, acc_balance):
        self.username = username             
        self.__acc_number = acc_number        
        self.__acc_balance = acc_balance      

    def __show(self):
        print("Username:", self.username)
        print("Account Number:", self.__acc_number)
        print("Account Balance:", self.__acc_balance) 

    def display(self):
        return self.__show()

acc1 = Account("Suraj", 123456789, 5000)
acc1.display()