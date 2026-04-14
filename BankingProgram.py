def showBalance(balance):
    print(f"Your balance is R{balance:.2f}")
    
def deposit():
    amount = float(input("Enter an amount to deposit: "))

    if amount < 0:
        print("*********************")
        print("Thats not a valid amount")
        print("*********************")
        return 0
    else:
        return amount    
def withdraw(balance):
    amount = float(input("Enter amount to withdraw: "))
    if amount > balance:
        print("*********************")
        print("Insufficient funds")
        print("*********************")
        return 0
    elif amount < 0:
        print("*********************")
        print("Amount must be greater than zero")
        print("*********************")
        return 0
    else:
        return amount
    
def main(): 
    
    balance = 0
    isRunning = True

    while isRunning:

        print("*********************")
        print("Banking program")
        print("*********************")
        print("1.Show Balance")
        print("2.Deposit")
        print("3.Withdraw")
        print("4.Exit")
        print("*********************")
    
        choice = input("Enter your choice (1-4) : ")

        if choice == '1':
           showBalance(balance)
        elif choice == "2":
            balance += deposit() 
        elif choice == "3":
            balance -= withdraw(balance)  
        elif choice == "4":
            isRunning = False
        else:
          print("*********************")
          print("Thats is an invalid choice")
          print("*********************")

    print("*********************")
    print("THANKS FOR BANKING WITH US")
    print("*********************")  

#if __name__ == '_main_':
main()