greet = input().casefold().strip()
if "h" in greet:
    print("$20")
elif "hello" in greet:
    print("$0")
else:
    print("$100")