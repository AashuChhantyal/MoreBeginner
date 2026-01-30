# This code will show you how to call the Computer Vision API from Python
# You can find documentation on the Computer Analyze Image method here
# https://westus.dev.cognitive.microsoft.com/docs/services/5adf991815e1060e6355ad444
# Use the requests library to simplify making a REST API call from Python
import requests

#We will need the json library to read the data passed back by the web service
import json
# We need the key to accesson Coputer Vision Service
SUBSCRIPTION_KEY = "cf229a23c3054905b5a8ad512edfa9dd"
# We need the address of our computer vision service
vision_service_address = "https:"
#Add the name of the function we want to call to address
address = vision_service_address + "analyze"

#According to the documentatio or the analyze image functions
#There are three optional parameters : language, details & visualFeatures
parameters = {'visualFeatures': 'Description,color',
              'language':'en'}

#Open the image file to get a file object containing the image to analyze
image_path = "./TestImages/PolarBear.jpg"
image_data = open(image_path, "rb").read()

#According to the documentation for the analyze image function
#we use HTTP post to call function
response = requests.post(address, headers= headers, params=parameters, data=image_data)

#Raise an execution if the call returns an error code
response.raise_for_status()

#Display the json results returned
results = response.json()
print(json.dumps(results))

# Print the value for requestId from JSON output
print()
print('requestedId')
print(results['requestId'])

#print the value for dominantColorBackground form the color keys
print()
print('dominantColorBackground')
print(results['color']['dominantColorBackground'])

#Print out all the tags in the description
print()
print('all tags')
for item in results['description']['tags']:
    print(item)

# Print out the first tag in the description
print()
print('first_tag')
print(results['description']['tags'][0])