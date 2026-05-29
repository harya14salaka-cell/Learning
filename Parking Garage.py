#---Parking Rate Receipt---
from datetime import datetime
#This is the current year from the SYSTEM CLOCK
current_year = datetime.now().year
print("---Welcome to the Smart Parking Validator---")
#Getting the CAR YEAR. Use integer so the system can see it as number value
car_year = int(input("What year was your vehicle manufactured? "))
#This is HOW LONG the car has been parked. Use float to handle the decimals
hours_input = float(input("How many hours did you park? "))
#Use the absolute abs() just in case the negative number appear
hours_parked = abs(hours_input)
#Getting the car's age to check the vintage discount
car_age = current_year - car_year
#The multi-tier condition logic for the discount
if car_age > 25:
    print("Vintage Vehicle detected (" + str(car_age) + " years old)! Special hourly rate applied.")
    hourly_rate = 3.0
else: 
    print("Standard Vehicle rate applied.")
    hourly_rate = 5.0
#This is the baseline bill
base_bill = hours_parked * hourly_rate
if hours_parked > 5:
    print("Long-stay reward activated: $10.00 VIP discount applied!")
    final_bill = base_bill - 10
else:
    print("No long-stay reward discount applied.")
    final_bill = base_bill
#This is the final receipt!
print("Total hours counted: " + str(hours_parked))
print("Parking total: " + str(final_bill))