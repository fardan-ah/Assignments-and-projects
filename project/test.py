verbs = ["purchased", "sold", "recieved"]

match (*verbs):
    case "purchased":
        print("purchased")
    case "sold":
        print("sold")
    case "recieved":
        print("recieved")
    case _:
        print("None")