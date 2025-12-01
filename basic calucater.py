num1 =int(input("enter a num :"))
num2 =  int(input("enter a num :"))
opertor = input("enter the opertor :")

if opertor == "*":
    print( "multi of two num:", num1 * num2)
elif opertor =="+":
    print("adition of two num:",num1 + num2)
elif opertor == "-":
    print("sub of two num :",num1 - num2)
elif opertor == "/":
    print("division of two num:", num1 / num2)
else:
    print("""invalid operator
          please enter a valid opearator""")
    