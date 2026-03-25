#project : daily expense tracker
#1. add and categorizes expense
#2. view and detailed list of recorded expenses n
#3. calculate the total expenditure
#4. save expenses to a file
#5. delete expenses from a file


import os

print("Expense Calculator".center(50))

travelrecord = {}

# Load previous data from file
def load_expenses():
    try:
        with open("record.txt", "r") as file:
            for line in file:
                name, amount = line.strip().split(",")
                travelrecord[name] = int(amount)
    except FileNotFoundError:
        pass
    except ValueError:
        print("Error loading records.")

# Add expense
def add_expense():
    name = input("Enter expense name: ")
    amount = int(input("Enter amount: "))
    travelrecord[name] = amount
    print("Expense added successfully")

# View expenses (from memory - always updated)
def view_expense():
    if not travelrecord:
        print("No expenses recorded.")
        return
    print("\n--- Expense Records ---")
    for name, amount in travelrecord.items():
        print(f"{name} : {amount}")

# Calculate total
def calculate_total():
    total = sum(travelrecord.values())
    print("Total expenditure:", total)

# Save to file
def save_to_file():
    with open("record.txt", "w") as file:
        for name, amount in travelrecord.items():
            file.write(f"{name},{amount}\n")

# Save and exit
def save_exit():
    save_to_file()
    print("Saved successfully. Exiting...")
    exit()

# Delete expense (auto update file)
def delete_expense():
    item = input("Enter item to delete: ")
    if item in travelrecord:
        del travelrecord[item]
        save_to_file()  # immediately update file
        print("Item deleted successfully")
    else:
        print("Item not found")

# Menu
def show_menu():
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total")
    print("4. Save and Exit")
    print("5. Delete Expense")

# Main program
load_expenses()

while True:
    show_menu()
    try:
        choice = int(input("Choose option (1-5): "))
    except ValueError:
        print("Please enter a number only.")
        continue

    if choice == 1:
        add_expense()
    elif choice == 2:
        view_expense()
    elif choice == 3:
        calculate_total()
    elif choice == 4:
        save_exit()
    elif choice == 5:
        delete_expense()
    else:
        print("Invalid choice")
