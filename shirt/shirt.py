import sys
from PIL import Image
from PIL import ImageOps

def main():
    if check_commands() == False:
        sys.exit(1)

    try:
        # Open shirt png file and given input image
        shirt = Image.open("shirt.png")
        input = Image.open(sys.argv[1])

        # Input size (width, length) of the png image
        size = shirt.size

        # Resize/Crop the given input
        input = ImageOps.fit(input, size)
        input.paste(shirt, shirt)
        input.save(sys.argv[2])
    except FileNotFoundError:
        print("Input does not exist")
        sys.exit(1)

def check_commands():
    if len(sys.argv) > 3:
        print("Too many command-line arguments")
        return False
    elif len(sys.argv) < 3:
        print("Too few command-line arguments")
        return False
    elif not(sys.argv[1].endswith((".jpg", ".jpeg", ".png"))) or not(sys.argv[2].endswith((".jpg", ".jpeg", ".png"))):
        print("Invalid output")
        return False
    elif sys.argv[1].endswith((".jpg",".jpeg")) and sys.argv[2].endswith("png"):
        print("Input and output have different extensions")
        return False
    elif sys.argv[2].endswith((".jpg",".jpeg")) and sys.argv[1].endswith("png"):
        print("Input and output have different extensions")
        return False

main()