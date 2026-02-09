'''Write a program in python to open a file for read operation. Also handle
FileNotFoundError.'''
filename=input("enter the file name you want to open: ")

try:
 f=open(filename,"r")
 content=f.read()
 print(content)
 f.close()
except FileNotFoundError:
 print("this file does not exist!!!")