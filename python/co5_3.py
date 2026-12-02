import csv

with open("python/students.csv","r") as f:
    content=csv.reader(f)
    for l in content:
        print(l)