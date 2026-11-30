n=int(input("Enter number of elements: "))
arr=list(map(int,input().split()))
target=int(input("Enter target element: "))
index=-1
for i in range(n):
    if arr[i]==target:
        index=i
        break
print(index)