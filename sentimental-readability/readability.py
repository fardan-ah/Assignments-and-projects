# TODO
import string
# Global length of  the string

def main():
    text = input("Text: ")

    # Letter per 100 words and sentences per 100 words
    words = count_words(text)
    letter = count_letters(text) / (words * 100)
    sentences = count_sentences(text) / (words * 100)

    # Coleman-Liau index
    CLI = 0.0588 * letter - 0.296 * sentences - 15.8
    if (CLI < 1.0):
        print("Before Grade 1")
    elif CLI > 1.0 and CLI < 1.4:
        print("Grade 1")
    elif (CLI >= 16.0):
        print("Grade 16+")
    else:
        min = 1.50
        max = 2.49
        for i in range(16):
            tmp = 1.0
            if CLI >= a and CLI <= b:
                i += 2
                print(f"Grade {i}")
            else:
                min += tmp
                max += tmp


def count_letters(rtext):
    letter = 0
    length = len(text)
    for i in range(length):
        if (text[i].isalpha()):
            letter += 1
    return letter



def count_sentences(stext):


def count_words(wtext):
    words = 0
    length = len()
    return words


main()