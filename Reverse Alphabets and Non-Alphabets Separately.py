
s=input()
lst=[]
for i in s:
     if(i.isalpha()):
        lst.append(i)
lst.reverse()      
j=0  
y=''
st=''
for i in s:
    
    if(i.isalpha()):
        if(len(st)!=0):
            y=y+st[::-1]
            st=''
            
            
        y+=lst[j]    
        j+=1       
           
           
    else:
        st=st+i
y=y+st[::-1]        
print(y)