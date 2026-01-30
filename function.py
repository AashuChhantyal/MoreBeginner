# import datetime     # print the datetime
# def print_time():
#     print('Task Completed')
#     print(datetime.datetime.now())
#     print()

# first_name = 'Aashu'
# print_time()

# for x in range(0,10):
#     print(x)
# print_time()

# first_name = input('Enter your first name?')
# first_name_initial = first_name[0:1]
# last_name = input('Enter your last name?')
# last_name_initial = last_name[0:1]
# print('Your initials are: ', first_name_initial+last_name_initial)

# def get_initial(name):
#     initial = name[0:1].upper()
#     return initial

# first_name = input("Enter your first name?")
# last_name = input("Enter your last name?")

# print('Your initials are: ', get_initial(first_name) + get_initial(last_name))

def get_initial(name, force_uppercase):
    if force_uppercase:
        initial = name[0:1].upper()
    else:
        initial = name[0:1]
    return initial

first_name = input('Enter your first name?')
first_name_initial = get_initial(first_name, False)

print('Your initial is: ', first_name_initial)