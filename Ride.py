a = "a"
aa = "aa"
ab = "ab"
b = "b"
ba = "ba"
bb = "bb"
#This is to get the input and strip it to lower case.
choice = input(
    "Enter whether you want Ola or Uber.\n"
    "a = Ola, b = Uber\n"
).strip().lower()

if choice == a:
    print("You have chosen Ola.")
    choice1 = input(
        "Do you want a Ola Cab or a Ola SUV?\n"
        "aa = Cab, ab = SUV\n"
    ).strip().lower()

    if choice1 == aa:
        print("You have successfully chosen an Ola Cab.")
    elif choice1 == ab:
        print("You have successfully chosen an Ola SUV.")
    else:
        print("Invalid Ola vehicle choice.")

elif choice == b:
    print("You have chosen Uber.")
    choice1 = input(
        "Do you want a Uber Minivan or a Uber Cab?\n"
        "ba = Minivan, bb = Cab\n"
    ).strip().lower()

    if choice1 == ba:
        print("You have successfully chosen a Uber Minivan.")
    elif choice1 == bb:
        print("You have successfully chosen a Uber Cab.")
    else:
        print("Invalid Uber vehicle choice.")

else:
    print("Invalid ride choice.")