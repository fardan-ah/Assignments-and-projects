import string
def main():
    emoji = input()
    emoji = convert(emoji)
    print(emoji)

def convert(text):
        if ":)" in text:
             text.replace(":)", "🙂")
        elif ":(" in text:
             text.replace(":(", "🙁")
        return text

main()
