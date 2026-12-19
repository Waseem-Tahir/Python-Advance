# read and write in files
# seek method is used to move pointer above it
with open('tempf.txt','r') as of:
      h=of.read()
    #   print("source file data is " ,repr(h))
      with open('temp_file2.txt','w') as iff:
           iff.write(h) 
    #   print("distination of file data is " ,repr(h))
           print(of.read())
# print("Content copied successfully!")
# print(of.read())