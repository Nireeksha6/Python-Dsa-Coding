arr = [10, 20, 30, 40, 50]
target = 40

for i in arr:
    if i == target:
        print("Found at index", arr.index(i))
        break
else:
    print("Not found")