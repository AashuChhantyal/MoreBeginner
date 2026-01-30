price = float(input('Enter a price'))

# if statements
# if price >= 1.00:
#     tax = 0.07
#     print(tax)

# if price >= 1.00:
#     tax = 0.07
# else:
#     tax = 0
# print(tax)

country = 'Canada'
# if country == 'canada'
# string comparisons are case sensitive
# if country.lower() == 'canada':
#     print('Oh look a canadian')
# else:
#     print('You are not from canada')


country_name = str.lower(input('Enter your country name: '))
province = str.lower(input('Enter your province: '))

if country_name == 'nepal':
    if province == 'kathmandu' or province == 'lalitpur':
        tax = 0.05
    elif province == 'butwal':
        tax = 0.07
    elif province == 'dharan':
        tax = 0.13
    else:
        tax = 0.15
else:
    tax = 0

print('Tax rate : '+str(tax))

# if gpa >= 0.85:
#     if gpa >= 0.70:
#         print('Well Done')

# if gpa >= 0.85 and gpa >= 0.70:
#     print('Well Done')