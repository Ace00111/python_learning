"""
# =========================
 List
# =========================

my_list = [10, 30, 20, 10]
print(my_list) #Ordered #Allow duplicates # indexed  #Mutable


# =========================
 Tuple 
# =========================

my_tuple = (10, 30, 20, 10)
print(my_list) #Ordered #Allow duplicates # indexed  # Immutable



# =========================
 Set 
# =========================
#Not ordered #No duplicates # Not indexed  #Mutable


.add 
.update
.remove
.discard
a |= {1,2}

Maths operation
.union == a|b
.intersection
.difference == a-b
.symmetric_difference

Relationship Question
.issubset
.supperset
.isdisjoint


a= {30, 20}
b = {30, 40, 50,60}
print(a.issubset(b)) 


# =========================
# Dictionaries
# =========================
#Ordered #Keys are unique, values allow duplicates # Not indexed(Keyed)  # Mutable

my_dict = {
    'a' : 10,
    'b' : 20,
    'c' : 30
}
print(my_dict)

Dict Methods
.get - returns the value safely, gives non if missing.
in (Operators) - checks if key is inside the dictionary
.keys - return all the Keys in your dictionary
.values - returns all the values in your dictionary
.item()when you need key and value together for looping, transforming data, building new dicts, comparing and more

#add, remove, update

user["name"] = "John" #Add
user["age"] = 37 #update
user.update({})
user.pop() #removes the key and returns the value 


user = {"id":1, "age":30, "city":"berlin"}
for key, value in user.items():
    print(key, value)


user.update({})

print(user)


#Creation


user = {"id": None,
        "name": None,
        "age": None,
        "city": None
        }

user = dict.fromkeys(["id","name","age","city"], None)

print(user)
"""

user = {"id": 1,
        "name": "Small Ace",
        "age": 70,
        "city": "Berlin"
        }


user_edited = {
    k : v.upper() #Expression
    for k,v in user.items() #Loop

    if  isinstance (v ,str) #Filter
}
    
print(user_edited)