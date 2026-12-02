import csv

student_data=[
    {
        "id":100,"name":"Eison","grade":"S"
    },
    {
        "id":101,"name":"Kessia","grade":"A+"
    },
    {
        "id":102,"name":"Joyal","grade":"F"
    },
    {
        "id":103,"name":"Sreeleakshmi","grade":"B" 
    }
]

with open("python/student_details.csv","w",newline="") as f:
    writer=csv.DictWriter(f,fieldnames=["id","name","grade"])
    writer.writeheader()
    writer.writerows(student_data)
with open("python/student_details.csv","r") as f1:
    content=csv.reader(f1)
    for l in content:
        print(l)
