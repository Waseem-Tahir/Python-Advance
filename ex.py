from csv import DictWriter
with open('dic.csv') as f:
    write_dic_incsv=DictWriter(f,fieldnames=['first_name','second_name','age'])
    write_dic_incsv.writeheader()