print("*"*35)
print("          BANK PASSBOOK          ")
print("*"*35)
pin = int(input("enter the pin :"))
balance = float(input("Enter the balance :"))
while True:
    if pin == 1234:
        print("-"*35)
        print("1.show balance")
        print("2.withdraw")
        print("3.deposit")
        print("4.exit")
        print("-"*35)
        choice = int(input("Enter your choice(1,2,3,4) :"))
        print("="*35)
        
        if choice == 1:
            print(f"your balance is {balance}")
            
        elif choice == 2:
            withdraw = float(input("Enter the withdraw amount :"))
            if withdraw > balance:
                print(f"Insufficient balance.you have only ${balance}")
            else:
                balance=balance-withdraw
                print(f"your total amt is {balance}")
            
        elif choice == 3:
            diposit = float(input("Enter the diposit amount :"))
            balance = balance + diposit
            print(f"your diposit amt is {balance}")
            
        elif choice == 4:
            break
            print("you are exit")
        else:
            print("invalid choice")
            
    else:
        print("invalid pin")
        break
print("*"*35)
print("            THANK YOU         ")
print("*"*35)
  