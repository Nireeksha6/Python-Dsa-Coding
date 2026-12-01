num = list(map(int, input("Enter numbers: ").split()))
k = int(input("Enter window size: "))
current_sum = sum(num[:k])
max_sum = current_sum

for i in range(k, len(num)):
    current_sum = current_sum - num[i-k] + num[i]

    if current_sum > max_sum:
        max_sum = current_sum

print("Maximum sum:", max_sum)
