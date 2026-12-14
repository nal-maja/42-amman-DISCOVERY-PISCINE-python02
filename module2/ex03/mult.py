first_number =float(input("enter your first number:\n"))
second_number = float(input("enter your second number:\n"))

result = first_number * second_number

print(f"{first_number:g}*{second_number:g}={result:g}")

if result<0:
    print("the result is negative.")
elif result >0:
    print("the result is positive.")
else:
    print("the result is positive and negative.")