# Lesson 01 - ASCII Coding

## What is ASCII?

ASCII stands for **American Standard Code for Information Interchange**.

ASCII is a character encoding system that represents letters, numbers, and symbols as numbers so computers can understand, store, and process text.

Example:

```text
A = 65
B = 66
a = 97
0 = 48
space = 32
Why do we use ASCII?

Computers do not understand letters directly.
They understand numbers and bytes.

So ASCII works like a translator between humans and computers.

Example:

Human sees: A
Computer stores: 65

We use ASCII to:

Store text in computers.
Send text between devices.
Understand bytes and encoding.
Solve cybersecurity and CTF challenges.
Important Python Commands
1. ord()

The ord() function converts a character into its ASCII number.

Example:

print(ord("A"))

Output:

65

Meaning:

A = 65
2. chr()

The chr() function converts an ASCII number into a character.

Example:

print(chr(65))

Output:

A

Meaning:

65 = A
3. print()

The print() function displays output on the screen.

Example:

print("Hello")

Output:

Hello
Code Explanation
Convert a character to ASCII number
letter = "A"

print("Character:", letter)
print("ASCII number:", ord(letter))

Explanation:

letter = "A"

This stores the character A inside a variable called letter.

ord(letter)

This converts the character inside letter into its ASCII number.

Output:

Character: A
ASCII number: 65
Convert ASCII number to character
number = 65

print("Number:", number)
print("Character:", chr(number))

Explanation:

number = 65

This stores the number 65 inside a variable called number.

chr(number)

This converts the number into a character.

Output:

Number: 65
Character: A
Convert a word to ASCII numbers
word = "Cyber"

print("Word:", word)
print("ASCII numbers:")

for char in word:
    print(char, "=", ord(char))

Explanation:

word = "Cyber"

This stores the word Cyber inside a variable called word.

for char in word:

This loop goes through each character in the word.

The word Cyber has these characters:

C
y
b
e
r

Each time, the variable char takes one character.

print(char, "=", ord(char))

This prints the character and its ASCII number.

Output:

C = 67
y = 121
b = 98
e = 101
r = 114
Decode ASCII numbers like a CTF challenge
numbers = [67, 84, 70]
message = ""

for n in numbers:
    message += chr(n)

print("Decoded message:", message)

Explanation:

numbers = [67, 84, 70]

This is a list of ASCII numbers.

message = ""

This creates an empty message.

for n in numbers:

This loop goes through each number in the list.

message += chr(n)

This converts each number to a character and adds it to the message.

Step by step:

67 = C
84 = T
70 = F

Final output:

Decoded message: CTF
Full Code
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
Summary

The most important commands in this lesson are:

ord("A")   # Convert character to ASCII number
chr(65)    # Convert ASCII number to character

ASCII helps us understand how text becomes numbers inside computers.

This is important in cybersecurity because many CTF challenges use encoding and decoding.