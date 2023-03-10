import string
def main():
    emoji = input()
    convert(emoji)

def convert(face):
    if face == ":)":
        face.replace(":)", "🙂")
    else:
        face.replace(":(", "😐")
    print(face)

main()
