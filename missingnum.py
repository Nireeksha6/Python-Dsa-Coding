n = 5
arr = [1, 2, 4, 5]

expected = n * (n + 1) // 2

actual = sum(arr)

missing = expected - actual

print(missing)