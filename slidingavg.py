num = list(map(int, input("Enter numbers: ").split()))
k = int(input("Enter window size: "))

current_sum = sum(num[:k])

print("Average:", current_sum / k)

for i in range(k, len(num)):
    current_sum = current_sum - num[i-k] + num[i]

    print("Average:", current_sum / k)