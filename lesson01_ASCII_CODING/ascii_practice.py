# Lesson 01 - ASCII Coding

# 1. Convert character to ASCII number
letter = "A"

print("Character:", letter)
print("ASCII number:", ord(letter))

print("----------------")

# 2. Convert ASCII number to character
number = 65

print("Number:", number)
print("Character:", chr(number))

print("----------------")

# 3. Convert word to ASCII numbers
word = "Cyber"

print("Word:", word)
print("ASCII numbers:")

for char in word:
    print(char, "=", ord(char))

print("----------------")

# 4. Decode ASCII numbers like a CTF challenge
numbers = [67, 84, 70]
message = ""

for n in numbers:
    message += chr(n)

print("Decoded message:", message)