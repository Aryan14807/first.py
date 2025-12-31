str1="Aryanbote"

print(str1)
print(len(str1))
str2="we are humans, live on this planet"
print(str2)
print(len(str2))
final_str=str1+str2
print(len(final_str))

chg=str1[6]
print(chg)

A="apnacollage"
print(len(A))
print(A[5])
print(A[1:5])
print(A[10])
print(A[1:len(A)])

print(A[-1:-4])
print(A[0])
D="APPLE"
print(D[0])
print(D[1:len(D)])
print(D)
print(D[-5:-1])
str="aryan bote"
print(str[4])
print(str[0:5])
print(str[:len(str)])
print(str[:])

str3="i am akshata"
print(str3.endswith("hata"))
print(str3[-10:])
print(str3[:])
str9=str3.capitalize()
print(str9)
print(str3.endswith("hata"))

str10="i am studying pyhton from apnacollagooooooooooo"
print(str10)
print(str10[1:])
print(len(str10))
print(str10[-9])
print(str10.replace("pyhton","java"))
print(str10[0:10])
print(str10[8])
print(str10.endswith("ooo"))
print(str10.capitalize())
print(str10.find("p"))
print(str10.count("o"))

strm="sea is sause in sauscer"

print(strm)
print(strm.count("s"))
print(strm.replace("sause","jeep"))
print(strm.endswith("cer"))
print(strm.find("use"))


colour ="purple"

if colour=="red":
    print("stop")
elif colour=="green":
    print("go")
elif colour=="yellow":
        print("wait")
else :
        print("traffic is so jaam,please wait")


marks=int(input("enter your marks:- "))

if marks>=90:
    print("Grade A")
elif marks>=80 and marks<=90:
    print("Grade B")
elif marks>=70 and marks<=80:
    print("Grade C")
else:
    print("non garde")

numbers=int(input("enter any no:-"))

if  numbers % 2==0:
    print("Even no")
else:
    print("no is neither even nor odd")


li list(range(1 ,100))
 even_numbers=  []
 odd_numbers= []

            for item  li;
            if {
                  even_numbers.append(item)  }

if age >=18:
print("you are elgible to vote")

else:
    print("you are not elgible to vote")

    
print("single vote, matters to take decision")

kite=["ayan","aryan","pratik",12,"sejal"]

print(kite)
print(kite[3])


numbers=[22,66,35,14,89]

print(numbers[:4])
print(numbers[:3])

print(numbers[-5:-5])
# list are muttable(it stores data of multiple type,either string,int,floating,we can subsitute any element from list by any other element)
numbers[2]=89
print(numbers)
# strings are immutable and we can't substitute any element from it

 str="absolute"
 str[2]="l"


print(max(numbers))
print(min(numbers))
numbers.append(99)
print(numbers)

numbers.insert(1,40)
print(numbers)

numbers.remove(22)
print(numbers)

numbers.pop(2)
print(numbers)

numbers.sort()
print(numbers)

numbers.reverse()
print(numbers)

# somosa,pizza,icecream

dishes=["somosa","pizza","ice cream"]
print(dishes)
print(len(dishes))