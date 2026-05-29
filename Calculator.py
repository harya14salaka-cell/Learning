#--Simple calculator exercise--
bill_amount = float(input("Enter customer's total spending ($): "))
if bill_amount >=100:
    discount_percent = 20
elif bill_amount >= 50:
    discount_percent = 10
elif bill_amount < 50:
    discount_percent = 0    
discount_amount = bill_amount * (discount_percent / 100)    
final_total = bill_amount - discount_amount
print("Discount applied: " + str(discount_percent) + "%")
print("You saved " + str(discount_amount))
print("Your final total is: $" + str(final_total))
#---Productivity Counter---
target_productivity = 2000
print(target_productivity)
current_productivity = int(input("Productivity: "))
remaining_productivity = target_productivity - current_productivity
if (remaining_productivity) > 0:
    print("Not yet achieved. You have: " + str(remaining_productivity) + " cases left.")
else:
    print("Congratulations. Enjoy your weekend!")