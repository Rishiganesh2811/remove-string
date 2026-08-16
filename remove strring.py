#write a program to remove paranthesid area in string
text = input('Enter a string: ')
result =''
inside = False
for char in text:
    if char == '(':
        inside = True
    elif char ==')':
        inside == False
    elif not inside:
        result += char

print('Result:',result)
#write a program to spilit a string at uppercase letterra.
text = input("Enter a string:")
result = ""
for char in text:
    if char.isupper():
        if result:
            result += " "
    result += char
out = result.split()
print("Result:", out)
