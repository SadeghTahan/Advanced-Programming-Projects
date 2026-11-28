import random

students=[]

first_names = ['ali', 'reza', 'ahmad', 'mohsen', 'mohammad', 'mahdi', 'sadegh', 'saeed', 'mehrdad', 'salim']
last_names = ['ahmadi', 'sahraei', 'kavvosi', 'solhi', 'hedayat', 'karimi', 'shademan', 'borhani', 'forotan', 'nazari']
courses_info = [('1001', 'math 1'),('1002', 'physic 1'),('1003', 'programming'),('1004', 'circuit 1'),('1005','linear control'),('1006','calculus 1'),('1007','electronuic'),('1008', 'ESP')]
for a in range(100):
    lessons = []
    number = random.randint(10000000 , 19999999)
    for i in range(8):
        grade = random.randint(0,21)
        lessons.append([courses_info[i] , grade])    
    student = [first_names[random.randint(0,9)] + ' ' + last_names[random.randint(0,9)], number, lessons]
    students.append(student)

def sum_grades(student):
    total = 0
    for lesson in student[2]:
        total += lesson[1]
    return total
        
def average(student):
    return sum_grades(student) / 8
   
for s in students:
    print(s[1 ], s[0], " total grades:", sum_grades(s), " average:", average(s))