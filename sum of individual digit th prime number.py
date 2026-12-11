#sum of individual digit th prime
import math
def is_prime(num):
    
    if(num==2 or num==3 or num==5 or num==7):
        return True
    else:
        for i in range(2,int((num**0.5))+1):
            if(num%i==0):
                
                return False
    return True

num=int(input())
max_number=int(max(str(abs(num))))
i=2
lst=[]

while(True):
    if(is_prime(i)):
        lst.append(i)
        
        
    if(len(lst)==max_number):    
        break
    i+=1    
sum=0  
 
while(num>0):
      q=num%10     
      sum+=lst[q-1]
      num=num//10     
        
print(sum)