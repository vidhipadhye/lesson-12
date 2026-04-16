# Convert decimal to binary using built-in function

num = int(input("Enter a decimal number: "))

binary = bin(num)

print("Binary equivalent is:", binary[2:])