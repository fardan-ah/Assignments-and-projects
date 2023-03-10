def main():
    emoji = convert(input())
    print(emoji)


def convert(text):
    text.replace("h", "🙂") or text.replace(":(", "🙁")
    return text
main()