# file handling
f=open('temp_file.txt')
# print(f.read())
# print(f.readline())
# print(f.readlines())
# print(f.tell())
# print(f"your cursor point is {f.tell()}")
# f.seek(0)
# print(f"now your cursor point is {f.tell()}")
# print(f.read())
# print(f"finally you cursor point is {f.tell()}")
for i in f:
    print(i,end="")

f.close()