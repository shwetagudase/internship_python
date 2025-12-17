students=[
    {'roll_no':1,'name':"shweta",'std':4,'marks':98.0},
    {'roll_no':2, 'name':"xyz", 'std':5, 'marks':89.0},
     {'roll_no':3, 'name':"pqr", 'std':6, 'marks':80.0}
]

print(students)

for value in students:
    print(f"Name = {value["name"]}")