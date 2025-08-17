# Check if s2 is a substring of s1

s1 = input("Enter the main string: ")
s2 = input("Enter the substring: ")

if s2 in s1:   # using 'in' operator
    print(True)
else:
    print(False)
