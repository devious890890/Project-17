def calculate_change(amount_due, Paid):
    change =  Paid - amount_due
    while change > Paid:
        print("Change Cannot be More than paid amount")
        break
    if change < Paid:
        print("Your change is = ", change)
calculate_change(2.5, 4)