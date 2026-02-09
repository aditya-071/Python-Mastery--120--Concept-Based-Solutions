#Write a python program to compute gross salary based on following parameters:-
#Basic Salary   HRA   DA
#1-4000          10%  50%
#4001-8000       15%  60%
#8001-12000      20%  70%
#More than 12000 25%  80%
#gs=bs+hra+da
#salary calculate
bs=int(input("enter the basic salary of the employee: "))
if bs<4000 :
 gs=bs+0.1*bs+0.5*bs
 print(gs,"is the gross salary of the employee.")
elif 4000<bs<8000 :
 gs=bs+0.15*bs+0.6*bs
 print(gs,"is the gross salary of the employee.")
elif 8000<bs<12000 :
 gs=bs+0.2*bs+0.7*bs
 print(gs,"is the gross salary of the employee. ")
else:
 gs=bs+0.25*bs+0.8*bs
 print(gs,"is the gross salary of the employee.")