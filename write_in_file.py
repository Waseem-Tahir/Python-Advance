# write in files
# w,r,+r


with open('temp_file2.txt','w') as f:  # it generate new file by it's own.
    f.write('hellow hi who am i ?')

with open ('temp_file.txt','a') as e:
    e.write("\n every one to get admission in it")  # for append on the end. 

# with open ('temp_file2.txt','w') as d:  # it erase previous data and store new data in it.
    # d.write("erase all")

with open ('temp_file2.txt','r+' ) as q:
    pass
with open ('temp_file2.txt','r+') as w:
    w.seek(len(w.read()))
    w.write("\nhellow how are you ")

