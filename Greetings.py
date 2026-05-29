my_name = "Novan"
birth_year = 1997
current_age = 2026 - birth_year

print(my_name)
print(current_age)
#---New Code---
my_name = input("What is your name? ")
print("Hello, " + my_name)
birth_year_text = input("What year were you born? ")
birth_year = int(birth_year_text)
age = 2026 - birth_year
print("You are " + str(age) + " years old!")
employment_career = int(input("When did you join this company? "))
working_tenurity = 2026 - employment_career
print("Congratulations! You have been " + str(working_tenurity) + " years with this company!")
#---Making Decision Exercise---
if working_tenurity >= 3:
    print("You qualify for the loyalty bonus!")
else:
    print("Keep up the good work!") 
#---Making desicion exercise 2---
working_hour = int(input("Login Time (hours): "))