# stings can be stored in variables
first_name = 'Aashu'
last_name = 'Chhantyal'
print(first_name)
print(last_name)
print()
print(first_name+last_name)
print('Hello ' + first_name + ' ' + last_name)
print()

# you can use functions to modify strings
sentence = 'The dog is named Sunny'
print(sentence.upper())
print(sentence.lower())
print(sentence.capitalize())
print(sentence.count('n'))

# the functions help us format strings we save to files and databases, or display to users

first_name1 = input('What is your first name?')
last_name2 = input('What is your last name?')
print("Hello, " + first_name1.capitalize() + ' ' + last_name2.capitalize())

# custom string formatting

output1 = 'Hello, ' + first_name + last_name
print(output1)

output2 = 'Hello, {}{}'.format(first_name,last_name)
print(output2)

output3 = 'Hello, {0}{1}'.format(first_name,last_name)
print(output3)

output4 = f'Hello, {first_name}, {last_name}'
print(output4)