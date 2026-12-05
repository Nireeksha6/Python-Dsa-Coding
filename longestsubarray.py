num=list(map(int,input("Enter numbers:").split()))
k=int(input("Enter window size:"))
left=0
current_sum=0
max_length=0
for right in range(len(num)):
    current_sum+=num[right]
    while current_sum>k:
        current_sum-=num[left]
        left+=1
    max_length=max(max_length,right-left+1)
print("Length of the longest subarray:", max_length)