#include <cs50.h>
#include <stdio.h>
#include <ctype.h>
#include <string.h>
int count_command(int c);
bool only_digits(string s);
int rotate(char c, int k);

int main(int argc, string argv[])
{
    //Check whether the command line prvided is correct or not
    count_command(argc);

    //Check for the charcters present inside argv[1] if they are digits or not
    if(only_digits(argv[1]) == false)
    {
        printf("Usage: ./caesar key\n");
        return 1;
    }

    else
    {
        return 0;
    }

    //convert arg[1] from string to an int
    int atoi(string argv[1]);

    //Prompt user for a plaintext
    string txt = get_string("plaintext: \n");

    //if the character is a letter rotate it with the key
    int ciph;
    for(int i=0; i<i+1;i++)
    {
       ciph = rotate(txt[i], atoi(&argv[1]));
    }
    printf("%i\n", ciph);
}

int count_command(int c)
{
    if( c == 2 )
        {
            return 1;
        }

        else
        {
            printf("Usage: ./caesar key\n");

            return 0;
        }
}

bool only_digits(string s)
{
    for(int i=0, len = strlen(s); i<len; i++)
    {
        if(isalpha(s[i]))
        {
            return false;
        }
    }
    return true;
}

int rotate(char c, int k)
{
    if(isupper(c) || islower(c))
    {
        c = (c + k) % 26;
    }

    return c;
}