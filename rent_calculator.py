# rent calculator in python

## inputs we need from the user
# total rent
# total food ordered for snacks
# electricity units spent
# charge per unit of electricity
# persons living  in room/flat

## output
# total rent per person

# get inputs from the user
rent = int(input("Enter your hostel/flat rent = "))
food = int(input("Enter the amount of food ordered ="))
electricity_spend = int(input("Enter the total of electricity spend = "))
charge_per_unit = int(input("Enter the charge per unit = "))
persons = int(input("Enter the number of persons living in room/flat = "))


# calculations
electricity_bill = electricity_spend * charge_per_unit
total_expense = rent + food + electricity_bill
per_person = total_expense / persons


# output
print("\n----- Expense Summary -----")
print(f"Total electricity bill = ₹{electricity_bill:.2f}")
print(f"Total expense = ₹{total_expense:.2f}")
print(f"Each person will pay = ₹{per_person:.2f}")
