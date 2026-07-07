

nums=[2,7,11,15]
target=9
seen={}

for index,num in enumerate(nums):
	complement=target-num
	if complement in seen:
		print(f"print the number {num} at index {index}")
		break
	seen[num]=index


#storing book information
book_information={"title":"The hobbit","author":"J R R Tolkien", "page":310, "available":True}
print(book_information)

#Accessing value
print(book_information["page"])

book_information["available"]=False
print(book_information)

book_information["shelf"]="A-4"
print(book_information)

del book_information["page"]
print(book_information)

if "condition" in book_information:
  print("Found")
 
for key,value in book_information.items():
  print(f" {key} : {value} ")
  
library = [
    {"title": "The Hobbit", "author": "J.R.R. Tolkien"},
    {"title": "1984", "author": "George Orwell"},
    {"title": "Dune", "author": "Frank Herbert"}
]

print(library[1]["title"])#prints 1984


catalog = {
    "The Hobbit": {"author": "J.R.R. Tolkien", "pages": 310},
    "1984": {"author": "George Orwell", "pages": 328}
}

print(catalog["1984"]["pages"])#prints 328


cart = {
    "user": "Alice",
    "books": ["The Hobbit", "1984", "Dune"]
}

cart["books"].append("daracula")
print(cart)


"""
Write a script that does the following:Add a new student named "David" who has scores [60, 65, 70].

Loop through the dictionary using .items().Inside the loop, calculate the average score for each student. (Hint: sum(scores) / len(scores))

Print each student's name and their calculated average score.

"""
classroom = {
    "Alice":[80,90,98],
    "Bob":[98,98,98],
    "Charlie": [95, 95, 100]
}
print("-------------------------‐-----------------")
#adding new person to there
classroom["David"]=([90,20,100])
print(classroom)

#calculate their average score
for name,scores in classroom.items():
	average_score=round(sum(scores)/(len(scores)), 2)
	print(f"Their average score {name} : {average_score}")
	
		
	


