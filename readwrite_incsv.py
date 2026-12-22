# read and write in csv files
from csv import DictWriter,DictReader

with open('dic.csv','r') as rf:
    with open('copy.csv','w',newline='') as wf:
        readcsv=DictReader(rf)
        writecsv=DictWriter(wf,fieldnames=['firstname','secondname','age'])
        writecsv.writeheader() 
        for row in readcsv:
            fname,lname,age=row['first_name'],row['second_name'],row['age']
            writecsv.writerow({'firstname':fname,"secondname":lname,'age':age})
        