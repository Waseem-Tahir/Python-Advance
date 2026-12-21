from csv import reader

with open('students.csv','r') as f:
    csv_reader=reader(f)
    next(csv_reader)  # it will skip the first line of the file.            
    for row in csv_reader:
      print(row)
