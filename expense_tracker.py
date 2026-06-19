import os


expense_name=[]
expense_amounts=[]

# loading data
if os.path.exists("expenses.txt"):
    with open("expenses.txt") as file:
        for line in file:
            name,amount=line.strip().split(",")
            expense_name.append(name)
            expense_amounts.append(int(amount))

try:
    budget = int(input("Enter your Monthly Budget (Pkr): "))
except ValueError:
    print("Invalid budget! Setting default to Pkr. 20000")
    budget = 20000

while True:
    # clear terminal
    os.system('cls' if os.name == 'nt' else 'clear')

    # main menu
    print("\n=========== Smart Expense Tracker ===========")
    print("1. Add Expense\n2. View Expense\n3. Exit")
    choice=input("Choise : ")
    
    if choice=="3":
        break
    
    elif choice=="1":
        name=input("Enter Expense name : ")
        try:
            amount=int(input("Enter Amount : "))
            expense_name.append(name)
            expense_amounts.append(amount)

            # save data
            with open("expenses.txt","a") as file:
                file.write(f"{name},{amount}\n")
                
            print("==========================")
            print("Expense added succesfully!")
        except ValueError:
            print("Please enter correct Amount!")
                
        # pause to clear terminal
        input("\nPress Enter to return Main Menu...")
    
    elif choice=="2":
        if len(expense_name) == 0:
            print("No Expenses yet!")
        else:
            print("-----Your Expenses-----\n")
            total=0
            for i in range(len(expense_name)):
                print(f"{i+1}. {expense_name[i]} ==> Pkr. {expense_amounts[i]}")
                total+=expense_amounts[i]
            print(f"\n----------Total Amount : {total}")

        if total>=budget * 0.8:
            print("\nWARNING: You have spent more than 80% of your budget!")
            print(f"Remaining Budget : Pkr. {budget-total}")

        # pause to clear terminal
        input("\nPress Enter to return Main Menu...")
    
    else:
        print("Please select 1, 2 or 3")