# TODO

def main():
    text = input("Text: ")

    # Letter per 100 words and sentences per 100 words
    words = count_words(text)
    letter = count_letters(text) / words * 100
    sentences = count_sentences(text) / words * 100

    # Coleman-Liau index
    CLI = (0.0588 * letter) - (0.296 * sentences) - 15.8
    if CLI < 1.0:
        print("Before Grade 1")
    elif CLI > 1.0 and CLI < 1.4:
        print("Grade 1")
    elif CLI >= 16.0:
        print("Grade 16+")
    else:
        min = 1.50
        max = 2.49
        for i in range(15):
            tmp = 1.0
            if CLI >= min and CLI <= max:
                i += 2
                print(f"Grade {i}")
            min += tmp
            max += tmp


def count_letters(rtext):
    letter = 0
    length = len(rtext)
    for i in range(length):
        # isalpha will check for the letters
        if (rtext[i].isalpha()):
            letter += 1
    return letter


def count_sentences(stext):
    sentences = 0
    length = len(stext)
    for i in range(length):
        # '.' , '!', '?' separates each sentence
        if stext[i] == '.' or stext[i] == '!' or stext[i] == '?':
            sentences += 1
    return sentences


def count_words(wtext):
    words = 1
    length = len(wtext)
    for i in range(length):
        # isspace will give the no. of words
        if (wtext[i].isspace()):
            words += 1
    return words


main()