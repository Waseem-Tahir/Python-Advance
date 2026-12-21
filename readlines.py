with open ('lines.txt','r') as l:
    lines=l.readlines(100)
    while len(lines) >0:
     print(lines)
     lines=l.readlines(100)