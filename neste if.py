weather = input("enter the weather:")
time_day = input("enter the time of the day:")

if weather == "sunny"and time_day == "day":
    print("you can play")
    if time_day == "day":
        print("go a head")
    else:
        print("stay at home")
elif weather == "rainy":
    print("stay at home")
    if time_day == "night":
        print("dont go out side ")
else:
    print("sleep")