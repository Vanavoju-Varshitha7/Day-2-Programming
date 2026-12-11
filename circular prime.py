#circular prime
def is_prime(num):
    
    if(num==2 or num==3 or num==5 or num==7):
        return True
    else:
        for i in range(2,int((num**0.5))+1):
            if(num%i==0):
                
                return False 
    return True

def rotate(length, first_digits, last_digit):
    a = last_digit * (10 ** (length - 1))
    b = a + first_digits
    return b
     
num=int(input())
temp=num
while(True):
    if(not(is_prime(num))):
        print('Not a circular')
        break
    else:
        length = len(str(num))
        last_digit = num % 10
        first_digits = num // 10
        num = rotate(length, first_digits, last_digit)
        
        
    if(temp==num):
        print('Circular prime')
        break
