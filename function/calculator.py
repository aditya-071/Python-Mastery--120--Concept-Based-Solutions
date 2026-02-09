def cal(x,y):
    sum = x+y
    sub = x-y
    mul = x*y
    if y!=0:
        div = x/y
    return[sum,sub,mul,div]   
n=int(input("enter fn: "))    
n1=int(input("enter fn: "))   
result=cal(n,n1)
print("result as list",result)  
      
