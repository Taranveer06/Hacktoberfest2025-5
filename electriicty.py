# Your code here
# Read the number of units
units = int(input())

bill = 0

# # First 100 units
# if units <= 100:
#     bill = units * 4
# else:
#     bill = 100 * 4
#     units -= 100

#     # Next 100 units (101–200)
#     if units <= 100:
#         bill += units * 5
#         units = 0
#     else:
#         bill += 100 * 5
#         units -= 100
            
#             # Next 100 units (201-300)
#         if units <= 100:
#             bill += units * 6
#             units = 0
#         else:
   
#             bill += 100 * 6
#             units -= 100

#             # Next 100 units (301–400)
#             if units <= 100:
#                 bill += units * 7
#                 units = 0
#             else:
#                 bill += 100 * 7
#                 units -= 100

#                 # Above 400 units
#                 bill += units * 8


if units<=100:
    bill=units*4
elif units<=200:
    bill=(units-100)*5+400
elif units<=300:
    bill=(units-200)*6+900
elif units<=400:
    bill=(units-300)*7+1500
else:
    bill=(units-400)*8+2200
# Add 10% surcharge
total_bill = bill + (0.10 * bill)

# Print final bill rounded to 1 decimal place
print(round(total_bill, 1))
