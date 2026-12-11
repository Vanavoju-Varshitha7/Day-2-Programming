#nth prime
n=int(input())
def is_prime(num):
    
    if(num==2 or num==3 or num==5 or num==7):
        return True
    else:
        for i in range(2,int((num**0.5))+1):
            if(num%i==0):
                
                return False
    return True            
count=0
i=2
while(True):
    
    if(is_prime(i)):
        count+=1
    if(count==n):
        print(i)
        break
            
    i+=1