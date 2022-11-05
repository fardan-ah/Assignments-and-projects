#include <cs50.h>
#include <stdio.h>
#include <ctype.h>
#include <string.h>

bool only_digits(string s);
int rotate(string c, int k);

int main(int argc, string argv[])
{
    //Check whether the command line prvided is correct or not

        if( argc == 2 )
        {
            return 1;
        }

        else
        {
            printf("Usage: ./caesar key\n");

            return 0;
        }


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
    int atoi(argv);

    //Prompt user for a plaintext
    string t = get_string("plaintext: \n");
    //if the character is a letter rotate it with the key
    printf("%s\n", rotate())
}

bool only_digits(string s)
{
    for(int i=0, len= strlen(s); i<len; i++)
    {
        if(isdigit(s[i]))
        {
            return true;
        }
        else
        {
            return false;
        }
    }
    return 0;
}

int rotate(string c, int k)
{
    for(int i=0, len=strlen(c) ; i<len; i++)
    {
        c[i] = i + k;

    }
    return c;
}