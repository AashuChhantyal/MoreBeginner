# we often need current date and time when logging errors and saving data
# to get current date and time
# we need to use datetime library
from datetime import datetime

current_datetime = datetime.now()
# the now function returns a datetime object

print('Today is: ', str(current_datetime))

# there are functions you can use with datetime object to manipulate dates
from datetime import datetime, timedelta
today = datetime.now()
print('Today is :' +str(today))

# timedelta is used to manipulate a period of time
one_day = timedelta(days = 1)
yesterday = today - one_day
print('Yesterday is :' +str(yesterday))

# use date functions to control date formatting
from datetime import datetime
current_datetime = datetime.now()
print('Day : '+str(current_datetime.day))
print('Month : '+str(current_datetime.month))
print('Year : '+str(current_datetime.year))

# sometime you receive date as a string and you need to convert it to datetime object
from datetime import datetime
birthday = input('When is your birthday(dd/mm/yyy)?')
birthday_date = datetime.strptime(birthday, '%d/%m/%Y')
print('Birthday :' + str(birthday_date))