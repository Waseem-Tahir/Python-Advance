# write dict in csv files
from csv import DictWriter
with open('dic.csv','w',newline='') as f:
    write_dic_incsv=DictWriter(f,fieldnames=['first_name','second_name','age'])
    write_dic_incsv.writeheader()


# writerow vs writerows
    # write_dic_incsv.writerow({'first_name':'waseem','second_name':'tahir','age':42})
    # write_dic_incsv.writerow({'first_name':'muhammad','second_name':'maisum','age':34})
    # write_dic_incsv.writerow({'first_name':'irfan','second_name':'faridi','age':22})
    write_dic_incsv.writerows([{'first_name':'waseem','second_name':'tahir','age':42},
                               {'first_name':'muhammad','second_name':'maisum','age':34},
                               {'first_name':'irfan','second_name':'faridi','age':22}])