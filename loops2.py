
                            ##for Loop##

foodlist=["mango","apple","chikoo"]

for item in foodlist:
    print(item)

schoollist=("NIT-delhi","pune","iit-mumbai","nit-kadakpur","nit-kurla")


for eachItem in schoollist:
    print("Collages visited by saumya",eachItem)


                             ##Range#
for i in range(1,6):
 print("iteration:",i)

 #syntax of range function
#range(start,stop,step)

for item in range(1,8,1):
   print(item)

for item in range(2,20,3):
   print(item)

for item in range(3,100,5):
   
   print(item)

for i in range(1,11,1):
   print(i*i)
   
# #to write multiplication table by using for loop
# #Ans
n=int(input("enter your no:- "))
tablerange=int(input("Enter your range:-"))


for i in range(1,tablerange+1,1):
   print(f"{n} * {i}={n*i}")
   i+=1

#saumya wants to print her username 5 times in uppercase letter using fro loop

for n in range(1,6,1):
   print("SAUMYASINGH",n)



#Q. to know how many countries visted by kaumya to write in next line using for loop
Countries=("alexa","bandra","soldier","kadakpur","america","europe","paris")

for item in Countries:
    print(item)

