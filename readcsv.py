# read csv file
from csv import DictReader
with open('students2.csv','r') as csv_s:
    csv_r=DictReader(csv_s,delimiter='|')
    print(csv_r)
    for row in csv_r:
        # print(row['name'])
        print(row['email'])
        
        # if you use different symbol on the place of sepration ',' in files then you
        #    need must need to use delimiter in you program.

        # need to kept in mind that both csv and py files are include in same file 
        #   other wise it generate error and doesn't extract that.
        
        # generaly we use at the place of seperation ',' . if any other then you must 
        #   need delimiter to use