#Dictionary is the built-in-data type in python consist of data in key-value pair 

#each key is unique and maps to value 

#dictionaries are unorderd,mutable(changeable) and don't allow duplicate keys
#if keys of same name is there but values among them is different then in such case value of updated key will be print
student= { 

    "name" : "saumya singh",
    "age" : 56,
    "city" : "sultanpur",
    
    

}
print(type[student])
# print(Student("name"))
print(student["age"])
print(student["city"])
print(student["name"])
student["city"]="badlapur"
print(student["city"])
print(type(student))
student["name"]="Pratik chavan"
print(student["name"])
print(student)
student["Bear"]="a animal living in polar areas" 
print(student)
print(student["Bear"])
student.pop("Bear")
print(student)

# #methods in dictionary to print any specific thing
print(student.keys())
print(student.values())
print(student.items())
print(student.items())
print(student.get("city"))

#1. crate a dictionary of named marks and add 3 subjects along with there value and print fianl dictionary

marks= {}

print(type(marks))

marks["maths"]=56
marks["chemistry"]=45
marks["bar"]=45

print(marks)

                  ###sets###
#sets are colllection of unorderd and unique items  
# they automatically delete the duplicate values in set and it is shown by curly braces{}

languages={"python","java","c++","c","python"}

print(languages)
print(type(languages))
languages.add("reactjs")
print(languages)
languages.remove("reactjs")
print(languages)

# #set do not entertain duplicacy

emptyset=set()
print(type(emptyset))  #output:- class<Set>

# #2. you given a list of foods convet it into set and print unique food that the pratik knows

fastfood=["pizza","burger","chines","panipuri","vadapav","vadapav"]
print(type(fastfood))
#How to convert list into set

fastfoodset = set(fastfood)
print(type(fastfoodset))

print("Divya knows these many languages",len(fastfoodset))


