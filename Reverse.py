n = int(input("Enter a number you want to reverse: "))

sign = -1 if n < 0 else 1
n = abs(n)
reversed_number = 0

while n > 0:
    digit = n % 10
    reversed_number = reversed_number * 10 + digit
    n //= 10

reversed_number *= sign
print("Reversed number:", reversed_number)