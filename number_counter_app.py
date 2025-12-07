text = input("Enter Something: ")

letters = 0 
numbers = 0
spaces = 0

for char in text:
    if char.isalpha():
        letters += 1 
    elif char.isdigit():
        numbers += 1
    elif char.isspace():
        spaces += 1 

print("Letters: ", letters)  
print("Numbers: ", numbers)  
print("Spaces: ", spaces)  