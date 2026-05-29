#Time Traveling Bouncer
from datetime import datetime
current_year = datetime.now().year
customer_name = input("Input your name: ")
customer_birth_year = int(input("Input your birth year: "))
customer_age = current_year - customer_birth_year
access_granted = False
#the age requirement
print(f"You are {customer_age} years old.")
if customer_age >= 21:
    print(f"You are eligible to enter. Welcome, {customer_name}. Enjoy the Platinum Club House at it's finest!")
    access_granted = True
elif customer_age >= 18:
    print("You are eligible to enter. Please party responsibly. Have a cold coke and enjoy the dance floor!")
    access_granted = True
else:
    print(f"You are underage. Enjoy a nice dinner at home and please comeback {18 - customer_age} years from now.")
#final print out
if access_granted:
    print(f"""
=======================
     NIGHT'S PASS       
=======================
Customer : {customer_name}

You will be accompanied to your table after completing the order.
Thank you for coming and enjoy the party!
""")