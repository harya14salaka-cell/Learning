#==Project Deadline Calculator==
from datetime import datetime
#--Today's exact date
today = datetime.now()
#ask deadline date with specific format
deadline_input = input("Enter project deadline (YYYY-MM-DD): ")
#Convert the text into python date
deadline_date = datetime.strptime(deadline_input, "%Y-%m-%d")
#Count the days!
time_remaining = deadline_date - today
#Extract the number of the whole days left
days_left = time_remaining.days
#the desicion making
if days_left > 0:
    print("You have " + str(days_left) + "days left to finish.")
elif days_left == 0:
    print("The deadline is now! Get the job done before the boss arrived! I'm begging y'all")
elif days_left < 0:
    print("We're cooked guys! We're " + str(abs(days_left)) + "day late!")