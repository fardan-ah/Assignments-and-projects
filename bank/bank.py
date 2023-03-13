greet = input().lower().strip()
if "h" in greet:
    print("$20")
elif greet == "hello":
    print("$0")
else:
    print("$100")