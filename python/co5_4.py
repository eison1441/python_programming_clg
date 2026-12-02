import csv

with open("python/students.csv","r") as file:
    data=csv.reader(file)
    for l in data:
        print(l[1])