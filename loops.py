#it is ued to run any repataive things in python. it is uesd to run task multiple times.
#loops are used to repeat a block of code multiple times 


#Q.1   Write a python program to print no from 1 to 10 using a while loop

num = 1

while num<=5:     #while loop run as long as condition is true
    print("Aryan Bote")
    num=num+1

print("Now we are out of the while loop")  


#Q.2

i = 1
while i<=5:
    print("Hello,saumya singh!")
    i += 1 #i = i+1

print("now we are out of while loop")

                                #practice Question#####

#Q.1   Write a python program to print no from 1 to 10 using a while loop

i= 1

while i<=10:
    print(i)
    i+=1

print("Now we are out of the loop")


# #Q.2 Write a python program to print no from 10to1 using a while loop

j=10

while j>=1:
    print(j)
    j=j-1
    print("j:- ",j)

print("Now we are out of the loop")


# #3. write a program to print even no from 1 to 50 using while lop

k=1

while k<=50:
        if(k%2 == 0):
            print(k)
        k= k+1


#4. write a program to print the sum of n natural no for ex. n=5 then 1+2+3+5=15

n=int(input("enter your no:- "))
sum=0
    
while (n>=1):
                sum= sum+n
                n=n-1
        
print("sum of n natural no:- ",sum)
print("n:-",n)
          

# #Q. sum of n natural no 9

n=int(input("enter your no:- "))
sum=0

while n>=1:
        sum=sum+n
        n=n-1
print("Sum of n natural no:- ",sum)
print("n=",n)


#write a program to print the pattern like *
                                            # **  
                                            # ***
                                            # ****


                   
#ans:- 

n=1

while n<=4:
    print("*" * n)
    n=n+1

print("we are out of the while loop")


n=5
while n>=1:
    print("SAumya singh",n)
    n=n-1

print("We are out of the loop")


#Q. write a multiplication table of any no using while loop till 10 nos

n=int(input("Enter any no:- "))
i=1

while i<=10:
    print(f"{n} * {i} = {n*i} ")
    i +=1

#Q. write a multiplication table of any no using for loop till 10 nos


n=int(input("Enter your no:- "))
table_range=int(input("Enter range of table:- "))

for i in range(1,table_range+1,1):
    print(f"{n} * {i} = {n*i}")
    i+=1

