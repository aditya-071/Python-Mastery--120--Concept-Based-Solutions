
#electricity bill
#electricity bill
unit=int(input("enter the consumption in unit "))
if unit<=150:
 bill=unit*2.40
 print(bill,"is total bill amount.")
elif unit>150 and unit<=300 :
 bill=150*2.40 + (unit-150)*3.00
 print(bill,"is the total bill amount")
else:
 bill=150*2.40 + 150*3.00 + (unit-300)*3.20
 print(bill,"is the total bill amount")