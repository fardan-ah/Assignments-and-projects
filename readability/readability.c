#include <cs50.h>
#include <stdio.h>
#include <string.h>
#include <ctype.h>

int count_letter(string text);
int count_words(string text);
int count_sentences(string text);

int main(void)
{
    string text = get_string("Text: ");
    int word = count_words(text);

    int letter = (count_letter(text)/word)*100;
    int sentence (count_sentences(text)/word)*100;

    int CLI = 0.0588* letter - 0.296 * sentence - 15.8;
    int a = 1;
    int b = 2;
    if(CLI < a)
    {
        printf("Before Grade 1\n");
    }

    else if(CLI < a + 0.5 && CLI > 1.0)
    {
        printf("Before Grade 1\n");
    }

    else if(CLI < 1.4 && CLI > 1.0)
    {
        printf("Before Grade 1\n");
    }

}

int count_letter(string text)
{
    int letter = 0;

    for(int i=0, len = strlen(text); i<len; i++)
    {
        if(isupper(text[i]) || islower(text[i]))
        {
            letter++;
        }
    }

    return letter;
}

int count_words(string text)
{
    int word = 1;

    for(int i=0, len = strlen(text); i<len; i++)
    {
        if(isspace(text[i]))
        {
            word++;
        }
    }

    return word;
}

int count_sentences(string text)
{
    int sentences = 0;

    for(int i=0, len= strlen(text); i<len; i++)
    {
        if(text[i] == '.' || text[i] == '!' || text[i] == '?' )
        {
            sentences++;
        }
    }

    return sentences;
}