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
    float word = count_words(text);

    float letter = count_letter(text)/word*100;
    float sentence = (count_sentences(text)/word)*100;
    float CLI = 0.0588* letter - 0.296 * sentence - 15.8;

    if(CLI < 1.0)
    {
        printf("Before Grade 1\n");
    }

    else if(CLI > 1.0 && CLI < 1.4)
    {
        printf("Grade 1\n");
    }

    else if(CLI >=16.0)
    {
        printf("Grade 16+\n");
    }

    float a = 1.5 , b = 2.4;

    for(int i = 0; i < 16.0; i++)
    {
        float dec = 1.0;
        if(CLI >= a && CLI <= b)
        {
            printf("Grade %i\n", i+2);
        }
        a = a + dec, b = b + dec;
// printf("%.3f %.3f\n", a,b);
// printf("%.3f \n",CLI);

    }

}

int count_letter(string text)
{
    float letter = 0;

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
    float word = 1;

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
    float sentences = 0;

    for(int i=0, len= strlen(text); i<len; i++)
    {
        if(text[i] == '.' || text[i] == '!' || text[i] == '?' )
        {
            sentences++;
        }
    }

    return sentences;
}