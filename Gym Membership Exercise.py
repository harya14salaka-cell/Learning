#---Gym Membership Tracker---
from datetime import datetime
#getting the current year
current_year = datetime.now().year
print("Welcome to the Fitness Plus Membership")
#getting the birth year
birth_year = int(input("What year were you born? "))
#calculating the age
member_age = current_year - birth_year
if member_age >= 60:
    print("Senior Discount unlocked! Your base monthly rate is $30.00.")
    base_rate = 30.0
else:
    print("Standard Adult Membership. Your base monthly rate is $50.00.")
    base_rate = 50.0
#attendance session input
sessions_input = float(input("How many sessions have you attended this month? "))
sessions_attended = abs(sessions_input)
#check the bonuses and penalty
if sessions_attended > 15:
    print("Incredible commitment! You earned a $15.00 Super Deduction!")
    final_bill = base_rate - 15.0
elif sessions_attended == 0.0:
    print("Uh oh! Zero attendance. A $10.00 motivation penalty has been added.")
    final_bill = base_rate + 10.0
else:
    print("Consistent effort! Standard monthly applied.")
    final_bill = base_rate
#The receipt
print(f"""
Total verified session: {sessions_attended} sessions.
Your total membership bill: ${final_bill}
Keep up the good work. Get stronger everyday!""")            