# Open output.txt as a text file for writing
stream = open('output.txt', 'wt')

print('\nCan I write to this file? ' + str(stream.writable()) + '\n')
stream.write('H')
stream.writelines(['ello', ' ', 'world'])
stream.write('\n')

names = ['Aashu', ' ', 'Chhantyal']
stream.writelines(names)

stream.write('\n')
stream.writelines('\n'.join(names))
stream.close()