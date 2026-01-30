# numbers can be stored as variables
pi = 3.145
print(pi)

# do math with numbers
first_num = 6
second_num = 2
print(first_num + second_num)
print(first_num ** second_num)

# when we add two different data types, we have to convert one data type to another
days_in_feb = 28
# print(days_in_feb + 'days in february')
print(str(days_in_feb) + ' days in february')

# number as string
num1 = '5'
num2 = '6'
print(num1 + num2)

first_n = input('Enter a first number ')
sec_n = input('Enter a second number ')
print(first_n + sec_n)

# numbers stored as strings must be converted to numeric values before doing math
f = input('Enter a first number ')
s = input('Enter a second number ')
print(int(f) + int(s))
print(float(f) + float(s))