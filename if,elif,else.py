weather = (input("enter the weather :"))
if weather == "sunny"  :
    print("you can play")
elif weather == "cloud" :
    print("you can stay outside")
elif weather == "rain":
    print("stay inside the house")
elif weather == "windy":
    print("play as you like ")
    print("or you can stay in house ")
elif weather == "storm":
    print(f"cant play today due to {weather}")
else :
    print("invalid weather")
    print("please enter the valid weather condition ")