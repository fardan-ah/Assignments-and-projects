import string
def main():
    emoji = input()
    emoji = convert(emoji)
    emoji.replace(":)", "🙂")
    print(emoji)

def convert(text):
        if ":)" in text:
             text.replace(":)", "🙂")
        elif ":(" in text:
             text.replace(":(", "🙁")
        return text

main()
