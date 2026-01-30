import json
#Create a dictionary object
person_dict = {'first': 'Christopher', 'last':'Harrsion'}
#Add additional key pairs to dictionary as needed
person_dict['City']='Seattle'

# Create a staff dictionary
staff_dict = {}
staff_dict['Program Manager'] = person_dict
#Convert dictionary to JSON object
staff_json = json.dumps(staff_dict)

#Print JSON object
print(staff_json)