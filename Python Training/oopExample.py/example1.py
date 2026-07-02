class Bank:
    def __init__(self):
        # self.__balance = int(input("Enter initial balance: "))
        self.__balance = 2000

    def transaction(self):
        if self.__balance < 0:
            print("Insufficient Balance")
        self.__balance += int(input("Enter deposit amount: "))
        print("Final Balance:", self.__balance)
        # print("PAISE HEE PAISE AAYE ..... ABHI TERE PAAS", self.__balance, "RUPEE HAIN")
        
        
        self.__balance -= int(input("Enter withdraw amount: "))
        print("Final Balance:", self.__balance)
        # print("THORA AARAM SE USE KRO BHAI, ABHI TERE PAAS SIRF", self.__balance, "RUPEE BACHE HAIN")
        
b = Bank()
b.transaction()
    