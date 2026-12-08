#match case
i=int(input("Enter a number: "))

match i:
    case 1:
        print("One")
    case 2:
        print("Two")
    case 3:
        print("Three")
    case _:
        print("Other")

exit()