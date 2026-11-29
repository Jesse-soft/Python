'''print("hello world")
name = "Jesse, Onyedire"
print(f"hello, {name}")
names =name.split(", ")
print(names)
print(f"your first name is {names[0]} and your last name is {names[1]}")
for name in names:
    name = name.lower()
    print(name)'''
while True:
    users_names = input("Please enter your name: ")
    if all(name.isalpha() for name in users_names.split()):
        users_names = users_names.split()
        print(f"Hello, {users_names[0]}")
        break
    else:
        print("Invalid input. Please enter a valid name.")

age = input("Please enter your age: ")


text = "I don't have any choice, do I?"
simple_tokens = text.split()
print("Built-in split():", simple_tokens)

# 2. Python Built-in: Regular Expressions (Removes punctuation, handles contractions roughly)
import re
re_tokens = re.findall(r"\b\w+'?\w*\b", text) #findall() finds all the words in the text using a regular expression pattern that matches word boundaries and optional apostrophes for contractions.
print("Regular Expressions:", re_tokens)

