arr = [0, 1, 0, 3, 12]

result = []

for i in arr:
    if i != 0:
        result.append(i)

zeros = len(arr) - len(result)

result.extend([0] * zeros)

print(result)