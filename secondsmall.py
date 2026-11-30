numbers = [3, 8, 12, 20, 25]
smallest = float('inf')
secondsmall=float('inf')
for i in numbers:
    if i<smallest:
        secondsmall=smallest
        smallest=i
    elif i<secondsmall and i!=smallest:
        secondsmall=i
print(secondsmall)