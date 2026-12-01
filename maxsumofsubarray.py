num=list(map(int,input("Enter the numbers:").split()))
k=int(input("Enter the value of k:"))
max_sum = 0
for i in range(len(num)-k+1):
    currentsum=sum(num[i:i+k])
    if currentsum>max_sum:
        max_sum=currentsum
print("Maximum sum of subarray of size", k, "is:", max_sum)