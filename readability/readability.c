#include <cs50.h>
#include <stdio.h>
#include <string.h>
#include <ctype.h>

int main(void)
{
    string text = get_string("Text: ");
    int letter = 0;
    int word = 0;

    for(int i=0, len = strlen(text); i<len; i++)
    {
        if(isupper(text[i]) || islower(text[i]))
        {
            letter++;
        }
    }
    printf("%i\n", letter);
    printf("%c\n", text[6]);

    // do
    // {
    //     word++;
    // }
    // while(text[i] !=  );
}