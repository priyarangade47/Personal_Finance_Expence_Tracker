# EXPENCE TRACKER PROJECT

expenses = [] #list of expenses in form of dictionary
print ("Welcome to the Expence Tracker Project")

while True:
    print ("===MENU===")
    print ("1. Add Expence")
    print ("2. View All Expences")
    print ("3. View Calculate Total")
    print ("4. Exit")

    choice = input("Enter your choice (1-4): ")

    # Add Expence
    if choice == '1':
        date = input("Enter the date: ")
        category = input("Enter the category (e.g., Food, Transport, Entertainment, Makeup): ")
        description = input("Enter the description: ")
        amount = float(input("Enter the amount: "))

        expense={
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }
        expenses.append(expense)
        print("\n  DONE BRO !!Expence added successfully!")

    # View All Expences
    if choice == '2':
        if len(expenses) == 0:
            print("\nNo expences found. JAO PEHELE KHARCHA KARKE AAO....")
        else:
            print("\nAll Expences:")
            count = 0
            for i, exp in enumerate(expenses, start=1):
                print(f"{i}. Date: {exp['date']}, Category: {exp['category']}, Description: {exp['description']}, Amount: {exp['amount']}")
                count += 1

    # View Calculate Total
    if choice == '3':
        total_amount = 0
        for exp in expenses:
            total_amount += exp['amount']
        print(f"\nTotal Amount: {total_amount}")

    # Exit
    elif choice == '4':
        print("\nThank you for using the Expence Tracker Project. Goodbye\n HAVE A NICE DAY!")
        break

    else:
        print("\nInvalid choice. Please try again.")

