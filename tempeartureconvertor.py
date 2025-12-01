temp = int(input("enter the temperature:"))
units = chr(input("enter the weather:"))

f = temp *(9 / 5) + 32 
k = 279 + temp 
c = (temp - 32)%(9%5)

if units == c :
    print(f"temperature in fahrenheit{f}")
    print(f"temperature in kelvin{k}")
elif units == k:
    print(f"temperature in fahrenheit{f}")
    print(f"temperature in celius{c}")
elif units == f:
    print(f"temperature in kelvin{k}")
    print(f"temperature in celius{c}")
else:
    print("invalid")


