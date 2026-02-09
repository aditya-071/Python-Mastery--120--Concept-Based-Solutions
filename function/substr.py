def substring(str,substr):
    if substr in str:
        return True
    else:
        return False
s1=("apple banana")
substr1=("banana")
result=substring(s1,substr1)    
print(result)