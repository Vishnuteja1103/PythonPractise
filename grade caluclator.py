t = int(input(f"telugu:"))
h = int(input(f"hindi:"))
e = int(input(f"english:"))
m = int(input(f"maths:"))
s = int(input(f"science:"))
so = int(input(f"social:"))
total = t+h+e+m+s+so
average = total/6
print(f"Total Marks :{total}")
print(f"Average marks:{average}")
if average >90:
    print("grade:A")
elif average >=80:
    print("grade:B")
elif average >=70:
    print("grade:C")
elif average >=60:
    print("grade:D")
elif average >=50:
    print("grade:E")
else:
    print("fail")
