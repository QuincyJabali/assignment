print("****Welcome to my app****")
print("1.Withdraw cash")
print("2.Change your pin")
print("3.Check Balance")

mpesa_balance=10000
mpesa_pin=12345


my=int(input("Enter choice: "))

if my == 1:
        amount=int(input("Enter anount: "))
        if amount>mpesa_balance:
                print("Insufficient funds")
        elif amount<=mpesa_balance:        
                balance=mpesa_balance-amount
                print(f"Your new balance is: {balance}")
                
      
elif my==2:
       old_pin=int(input("Confirm pin"))
       if old_pin!=mpesa_pin:
               print("Wrong pin")
       elif old_pin==mpesa_pin:
               new_pin=int(input("Enter new pin: "))      
               print(f"Your new pin is: {new_pin}")
elif my==3:
        print(mpesa_balance)    
else :
        print("Invalid entry")    

   


 # def new_Balance(amount):
        #         if amount>mpesa_balance:
        #                 print("Insuficient funds")
        #         elif amount<=mpesa_balance:
        #                 mpesa_balance-=amount  
        #                 return mpesa_balance
        #         amount=int(input("Enter amount: "))
        #         two=amount
        #         print(two)      
       

    # amount=int(input("Enter anount: "))
        # if amount>mpesa_balance:
        #         print("Insufficient funds")
        # else:        
        #         balance=mpesa_balance-amount
        #         print(balance)

# def entry(amount,mpesa_balance):
            
        #     new_balance=mpesa_balance-amount
        #     return new_balance
        
        # mpesa_balance=10000
        # amount=int(input("Enter amount"))

        # enter= entry(amount,mpesa_balance)
        # print(f"Your new balance is: {enter}")


# def entry(amount):
#         mpesa_balance=mpesa_balance-amount
#         return mpesa_balance
# amount=int(input("Enter amount"))

# new_balance= entry(amount)


# def interest(p,r,t):
#     prt=p*r/100*t
#     return prt

# p=int(input("Entr principle amount: "))
# r=float(input("Enter rate: "))
# t= int(input("Enter time: "))

# si= interest(p,r,t) 
# print(si)


# def entry(value1,value2):
#     value1==1 
#     value2==2
#     return value1,value2
# value1=int(print("Enter choice"))
































































































































































































