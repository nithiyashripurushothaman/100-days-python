
numbers = []

n = int(input("Enter how many numbers: "))

for i in range(n):
    num = int(input("Enter a number: "))
    numbers.append(num)

numbers = list(set(numbers))
numbers.sort()

print("Second largest number is:", numbers[-2])
