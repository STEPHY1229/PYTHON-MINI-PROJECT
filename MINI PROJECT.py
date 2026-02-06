#                                           MINI PROJECT


# without while 1:
card=input("Insert the CARD:").lower()
balance=100000

if card != "c":
    print("Invalid Credentials")
    print("Please Insert the Correct CARD")
    
else:
    print("Welcome Hani")
    pin=int(input("Enter the PIN:"))

    if pin==1234:
        print("LOGIN SUCCESSFUL")
        print("Choose the below Options:")
        print("1.Balance Enquiry")
        print("2.Withdraw")
        choice=int(input("choice:"))
        
        if choice==1:
            print("Your Available Balance is:",balance)
            
        elif choice==2:
            amount=int(input("Enter the Amount you want to withdraw:"))
            
            if amount <= 0:
                print("Invalid Amount")
                
            elif amount<=balance:
                remain=balance-amount
                print("Your Withdrawn Amount is:",amount)
                print("Your Available Balance is:",remain)
                
            else:
                print("Insufficient Balance")
                
        else:
            print("Incorrect Option")
            
    else:
        print("Invalid PIN")






# with while 1:
'''card=input("Insert the CARD:").lower()
balance=100000

if card != "c":
    print("Invalid Credentials")
    print("Please Insert the Correct CARD")
    
else:
    print("Welcome Hani")
    pin=int(input("Enter the PIN:"))

    if pin==1234:
        print("LOGIN SUCCESSFUL")

        while 1:
            print("Choose the below Options:")
            print("1.Balance Enquiry")
            print("2.Withdraw")
            choice=int(input("choice:"))
                
            if choice==1:
                print("Your Available Balance is:",balance)
                    
            elif choice==2:
                amount=int(input("Enter the Amount you want to withdraw:"))
                    
                if amount <= 0:
                    print("Invalid Amount")
                        
                elif amount<=balance:
                    remain=balance-amount
                    print("Your Withdrawn Amount is:",amount)
                    print("Your Available Balance is:",remain)
                    break
                    
                else:
                    print("Insufficient Balance")

            else:
                print("Incorrect Option")
                    
    else:
        print("Invalid PIN")'''

# MAM TOLD

acc=100000
while 1:
    pwd=1234
    card=input("insert card")
    if card=="c":
        print("Welcome Hani")
        password=int(input("enter password:"))
        if password==pwd:
            opt=int(input("choose options\n 1. bal enq \n2.withdraw"))
            if opt==1:
                print("your bal:",acc)
            elif opt==2:
                money=int(input("enter money"))
                balance=acc-money
                account=balance
                print("balance",balance)
            else:
                print("exit....")
        else:
            print("incorrect password")
    else:
        print("invalid card")






































