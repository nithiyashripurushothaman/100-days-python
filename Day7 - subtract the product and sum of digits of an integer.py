
n = int(input("Enter an integer: "))

product = 1
sum_digits = 0

while n > 0:
    digit = n % 10

    product = product * digit
    sum_digits = sum_digits + digit

    n = n // 10

result = product - sum_digits

print("Product of digits:", product)
print("Sum of digits:", sum_digits)
print("Difference:", result)
