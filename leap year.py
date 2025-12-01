#leap year .py
year = int(input("enter the year:"))

if year%100 ==0 and year%400 != 0 :
    print("it was not leap year")
elif  year%4 ==0:
    print("it is a leap year")
else :
    print("it was not a leap year")
