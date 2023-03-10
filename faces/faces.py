def main():
    emoji = convert(input())
    print(emoji)


def convert(text):
    text.replace(":)", "🙂") or text.replace(":(", "🙁")
    return text
main()