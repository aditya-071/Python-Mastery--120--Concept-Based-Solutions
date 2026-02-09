def search(nl,tar):
    if tar in nl:
        return nl.index(tar)
    else:
        return False
    
    
list=[0,1,2,3,4,15,6,7,8,9]
find=15 
result=search(list,find)
print(result)