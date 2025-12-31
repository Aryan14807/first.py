#MINI PROJECT- COUNTDOWN TIMER

#GOAL:
#PRINT A COUNTDOWN BEFORE SOMETHING "EXCITING" HAPPENS(LIKE "LAUNCHING........." OR "HAPPY NEW YEAR")
import time

Count=int(input("Enter countdown no:- "))

print("\n Countdown starts now:- ")

for i in range(Count,0,-1):
    print(i)
    time.sleep(1)

print("Wooo!, Happy new year")


