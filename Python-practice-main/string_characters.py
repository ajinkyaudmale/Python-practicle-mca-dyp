# Write a Python program to accept a string and display each character in forward and reverse order using a while loop# Accept a string
s = input("Enter a string: ")

# Display characters in forward order
print("Characters in Forward Order:")
i = 0
while i < len(s):
    print(s[i])
    i = i + 1

# Display characters in reverse order
print("Characters in Reverse Order:")
i = len(s) - 1
while i >= 0:
    print(s[i])
    i = i - 1