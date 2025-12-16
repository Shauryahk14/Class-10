#car or bike
choice = input("car or bike?:")
if choice == "car":
    car = input("which car do you want BMW or Tesla:")
    if car == "BMW":
        print("nice choice")
    else:
        print("mid choice")
else:
    bike = input("Yamaha or Honda")
    if bike == "Yamaha":
        print("nice choice")
    else:
        print("also nice choice")