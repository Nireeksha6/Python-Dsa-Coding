num=list(map(int,input("Enter numbers:").split()))
positive=0
negative=0
zero=0
for i in num:
    if i>0:
        positive+=1
    elif i<0:
        negative+=1
    else:
        zero+=1
print("Positive numbers:", positive)
print("Negative numbers:", negative)        
print("Zero numbers:", zero)