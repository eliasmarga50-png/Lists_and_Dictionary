

nums=[1,2,3,4,5]
nums[2]=10
print(nums[0:])

doubled=[x*2 for x in nums]
print(doubled)

yes=["Elias",(2,3),{"elias":"Marga"},[4,5]]
print(yes[3])

#since list follows last in first out
patients=["john","Aisha","carlos"]
patients.insert(0,"Diana")

print(patients)

#when doctor arrives the lastin elements removed
patients.pop(0)
print(patients)


from operator import itemgetter
inventory=[["labtop",5],["mouse",12],["keyboard",8],["monitor",3]]

"""A shipment arrives! Find the "keyboard" in the list and increase its stock count by 10.
"""
for i in inventory:
	if i[0]=="keyboard":
		i[1]+=10
print(inventory)

"""An item runs out. Remove the "monitor" entirely from the inventory list.
"""
inventory=[i for i in inventory if i[0]!="monitor" ]
print(inventory)

"""Sort the final inventory list so that items are ordered by their stock counts, from highest to lowest (descending order).
"""

inventory.sort(key=itemgetter(1),reverse=True)


#Print the final inventory list.
print(inventory)


prices = [12, 4, 25, 8, 3, 15]
"""
You decide not to buy any item that costs more than 10. Filter the list to keep only the prices that are 10 or less.
"""
filtered_price=[i for i in prices if i<=10]
#print filtered prices
print("filtered prices(10 or less)",filtered_price)

#Sum up the remaining prices to find your total bill.

total_bill=sum(filtered_price)
#print total bill
print(total_bill)


class_A = ["Alice", "Bob", "Charlie"]
class_B = ["David", "Eva", "Frank", "Grace"]

#we can use several method

#using + operator
all_students=class_A+class_B
print(all_students)


#using list comprehension

all_students=[i for i in class_A]+[j for j in class_B]
print(all_students)

#using itertools.chain()
import itertools
combined_students=list(itertools.chain(class_A,class_B))
print(combined_students)

#using .extend() method
class_A.extend(class_B)
print(class_A)

"""
The competition rules state that only the middle 3 students from the combined list can be on the starting team. Use list slicing to extract them.Hint: You want the 3 students in the middle of your final 7-student list (indices 2, 3, and 4).
"""
starting_team=all_students[2:5]

#Print the all_students list and the final starting team list.


print(starting_team)
print(all_students)



#DICTIONARIES
profile={"username":"coder123", "score":85, "status":"active"}

#user just completed
profile["score"]=100

profile["country"]="canada"

print(profile)

#using .get() method
print(profile.get("orange",0))

#using .key() .values() .items()
print(profile.keys())
print(profile.values())
print(profile.items())

# .items() help us to loop through
for identity, showcase in profile.items():
	print(f"your {identity} : {showcase}")
	
# .pop(key) remove and return its value

print(profile.pop("country"))
print(profile)

#.popitem()
print(profile.popitem())
print(profile)

#  .update()  

ella={"name":"Elias","age":10,"sex":"M"}
new={"country":"Ethiopia","age":20}
ella.update(new)

print(ella)
