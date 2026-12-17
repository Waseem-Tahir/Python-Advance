# file opening with blocks 
with open('temp_file.txt') as f:
    data=f.read()
print(data)
print(f.closed)


# with block is not usesd with file handling it uses with other that we will learn 
# file opening with 'with block()' helps you keep simple a program
# with 'with block' you don't need to close the file it already do it