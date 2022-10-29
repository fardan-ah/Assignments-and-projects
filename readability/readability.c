#include <cs50.h>
#include <stdio.h>
#include <string.h>
#include <ctype.h>

int count_letter(string text);
int count_words(string text);

int main(void)
{
    string text = get_string("Text: ");

    printf("%i letters\n", count_letter(text));
    printf("%i words\n", count_words(text));

    // do
    // {
    //     word++;
    // }
    // while(text[i] !=  );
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

int count_word(string text)
{
    int word = 0;
}