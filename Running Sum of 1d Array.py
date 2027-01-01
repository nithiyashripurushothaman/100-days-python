
numbers = list(map(int, input("Enter numbers: ").split()))

total = 0
result = []

for num in numbers:
    total = total + num
    result.append(total)

print("Running Sum:", result)
