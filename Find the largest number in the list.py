
numbers = []

n = int(input("Enter how many numbers: "))

for i in range(n):
    num = int(input("Enter a number: "))
    numbers.append(num)

largest = max(numbers)

print("Largest number is:", largest)
