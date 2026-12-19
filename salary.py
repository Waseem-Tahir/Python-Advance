# salary daitail
with open('salary.txt','r') as of:
    with open('outpusalary.txt','w') as iff:
     for line in of.readlines():
        p,q=line.split(',') 
        iff.write(f"{p} salary is {q}")