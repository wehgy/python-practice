try:
    total_bill = float(input("Total bill amount? "))
    people = int(input("How many people will split the bill? "))
    each_person = total_bill / people
    print(f"Each person owes ${each_person:.2f}")
except ValueError:
    print("Enter a proper value.")
except ZeroDivisionError:
    print("Number of people cannot be zero.")