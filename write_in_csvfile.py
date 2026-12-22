# write in csv file
from csv import writer

with open('writecsv.csv','w',newline='') as f:
    write_in_csvfile=writer(f)
    # write_in_csvfile.writerow(['name','email'])
    # write_in_csvfile.writerow(['waseem','wt2200394@gmail.com'])
    # write_in_csvfile.writerow(['maisum','mai5303344@gmail.com'])
    # write_in_csvfile.writerow(['farhan','fa920063544@gmail.com'])

    write_in_csvfile.writerows([['name','email'],['waseem','wt2308394@gmail.com'], 
    ['maisum','mai5203344@gmail.com'],['wahab','wab4422883@gmail.com']])


    # if you want to write all that in one line you must include "newline=''" at upper line
    #    and also take care to write witerwows s at the end of row.