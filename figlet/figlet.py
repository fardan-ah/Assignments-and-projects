import sys
from pyfiglet import Figlet
from random import choice

figlet = Figlet()
fonts = figlet.getFonts()

if len(sys.argv) == 1:
    text = input("Input: ")
    style = choice(fonts)
    figlet.setFont(font=style)
    print(figlet.renderText(text))

elif len(sys.argv) == 3 and sys.argv[2] in fonts and sys.argv[1] in ['-f', '--font']:
    text = input("Input: ")
    figlet.setFont(font=sys.argv[2])
    print(figlet.renderText(text))
else:
    print("Invalid usage")
    sys.exit(0)