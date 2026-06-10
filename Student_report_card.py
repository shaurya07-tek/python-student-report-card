name= input("Your name: ")
marks1= int(input("your maths marks: "))
marks2= int(input("your chemistry marks: "))
marks3= int(input("your physics marks: "))

student= {
    "name": name,
    "chemistry": marks2,
    "maths": marks1,
    "physics": marks3,
}

def add(marks1, marks2, marks3):
	return marks1 + marks2 + marks3

total= add(marks1,marks2,marks3)
print(total)

student["total"]= total

percentage= (total / 300) * 100
print(percentage)

student["percentage"]= percentage

if percentage >= 40:
	print("pass!")
else:
	print("fail!")
	
student["result"]=result
