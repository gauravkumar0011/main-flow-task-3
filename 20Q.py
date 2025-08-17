def decimal_to_binary(n):
    if n == 0:
        return "0"
    binary = ""
    while n > 0:
        binary = str(n % 2) + binary  # store remainder
        n //= 2                       # divide by 2
    return binary

# Input
n = int(input("Enter a decimal number: "))
print("Binary:", decimal_to_binary(n))
