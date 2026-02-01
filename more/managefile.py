# Open managefile.txt file to write text
stream = open('managefile.txt', 'wt')

# Write the word demo to the file stream
stream.write('demo!')

# Move back to the start to the file stream
stream.seek(0)

# Write the word cool to the file stream
stream.write('cool')

# Flush the file stream contents to the file buffer
stream.flush()

# Flush the file and close the file
stream.close()