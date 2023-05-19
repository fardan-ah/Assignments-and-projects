import sys

def main():
    check_commands()

def check_commands():
    if len(sys.argv) > 3:
        print("Too many command-line arguments")
        return False
    elif len(sys.argv) < 3:
        print("Too few command-line arguments")
        return False
    elif not(sys.argv[1].endswith((".jpg", ".jpeg", ".png"))) or not(sys.argv[2].endswith((".jpg", ".jpeg", ".png"))):
        print("Invalid output")
    elif sys.argv[1].endswith((".jpg",".jpeg")) and sys.argv[2].endswith("png")

main()