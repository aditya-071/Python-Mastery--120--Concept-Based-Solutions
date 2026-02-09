#sum of the digit of the given number
num=int(input("enter the number you want the sum of their digit: "))
sum_of_digit=0
temp_no=num
while(temp_no>0):
 digit=temp_no%10
 sum_of_digit=sum_of_digit+digit
 temp_no=temp_no//10
print("sum of the digit of the",num,"is: ",sum_of_digit)
