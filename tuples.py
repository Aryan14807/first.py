#tupels are immutable(cannot be changed after creation). in this indexing value change cannot occur. we can only substitute the values at index no
#can store multple values like list. it is built in data type
#tuple does not support item assignment
tup=(89,56,12,23)

print(type(tup))

tup1=("banana","apple","chikoo","orange","lemon","banana")

print(tup1)
print(len(tup1))
print(type(tup1))
print(tup1.count("banana"))

print(tup1.index("lemon"))
print(tup1)

tup2=(1,)#single value tuple(single element tuple should put comma after element them)
print(type(tup2))

movie1=input("emter 1st favourite movie:- ")
movie2=input("emter 2nd favourite movie:- ")
movie3=input("emter 3rd favourite movie:- ")

movies=[movie1,movie2,movie3]

print(movies)
print(type(movies))


map=(87,64,33,95,76)

print(map)
print(max(map))
print(min(map))

marks=int(input("Enter your matks:-" ))

if marks >=90:
    print("Grade A")
elif marks>=80 and marks<=90:
    print("Grade B")
elif marks>=70 and marks<=80:
    print("grade c")
else:
    print("non grade")