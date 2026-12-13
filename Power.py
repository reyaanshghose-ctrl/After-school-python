#Taking the input for the base and exponent.
base = float(input('Enter the base:'))
exp = int(input("Enter the exponent: "))

result = 1

#This is to make sure the loop will run smoothly if the user has entered negative numbers.
for _ in range(abs(exp)):
    result *= base

if exp < 0:
    result = 1 / result

print(base, "To the power of", exp, "is", result)