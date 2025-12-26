# a=string("6")
# b=6.23

# print(type(a))
# print(a+b)

# value=int(input("you entered:- "))##"45","aryan"
# # print("your age",value)
# print("entered your age:- ",value)

# print(type(value))


# name=input("enter your name- ")
# age=int(input("enter your age:- "))
# marks=float(input("enter your marks:- "))

# print(name,age,marks)

# print("hello i am ",name)
# print("my age is:- ",age)
# print("my marks obtained is:- ",marks)

# print(type(name),type(age),type(marks))

# side=int(input("enter side of square:- "))
# print("area of square:- ",side**2)

#wap to find the 3 no written by user to see the largest no among it

# a=input("enter 1st int no:- ")
# b=input("enter 2nd int no:- ")
# c=input("enter 3nd int no:- ")

# if(a>=b and a>=c):
#     print("first no is largest",a)
# elif(b>=c ):
#     print("second no is largest",b)
# else:
#     print("third no is largest",c)

# number=int(input("enter your no:-"))

# if(number% 7==0):
#     print("multiple of 7")
# else:
#     print("not multiple of 7")

# str=["karan","5","bal"]
     
# str[0]="akshata"
# print(str)
# print(type(str))
# print(type(str[2]))
# print(str[1:len(str)])
# print(len(str))

# marks=["karan",56,65.3,84.0]
# marks[0]="ajit"
# print(marks)
# print(len(marks))
# print(marks[3])
# print(type(marks))
# print(type(marks[3]))
# print(marks[0:3])
# print(marks[1:])
# print(marks[-4:-2]) 

# marks=[2,1,3]

# print(marks)
# print(marks.sort())
# print(marks)
# print(marks.append(6))
# print(marks)


# list=["banana","litchi","apple"]
# print(list.sort(reverse=True))
# print(list)
# print(list.reverse())
# print(list)
# print(list.sort())
# print(list)
# print(list.insert(2,"maple"))
# print(list)



# k=[1,6,9,8,1]
# print(k.insert(2,"spple"))
# print(k)
# print[k.remove(1)]
# print(k)

# h=[1,2,3,5,5,6]
# print(h.remove(5))
# print(h)
# print(h.pop(2))
# print(h)

#palidro means repeat of words

# list1=[1,2,3,2,1]

# A=list1.copy()
# A.reverse()

# if(A==list1):
#     print("pallidrome")
# else:
#     print("not pallindrome")


# list1=[1,2,3,4,5,6,1,2,3]
# S=list1.copy()
# S.reverse()

# if(list1==S):
#     print("palindrome")
# else:
#     print("not palindrome")


# tup=["c","D","A","A","B","B","A"]

# tup.sort()
# print(tup)

info={
    "name":"shradha",
    "list":"aryan",
    "marks":[89,56,65],
    12.33:"bote",
}

print(info)
print(type(info))
print(info["name"])
info["name"]="aryan"
print(info["name"])
print(info)

info["cgpa"]="56.33"
print(info)

print(info[12.33])
info[12.33]="akshata"
print(info)
print(info[12.33])