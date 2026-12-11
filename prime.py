def is_prime(num):
    
    if(num==2 or num==3 or num==5 or num==7):
        return True
    else:
        for i in range(2,int((num**0.5))+1):
            if(num%i==0):
                
                return False
    return True 

num=int(input())
if(is_prime(num)):
    print("Prime Number")
else:
    print("Not a Prime Number")