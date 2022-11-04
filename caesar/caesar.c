#include <cs50.h>
#include <stdio.h>
#include <ctype.h>
#include <string.h>

bool only_digits(string s);

int main(int argc, string argv[])
{
    //Check whether the command line prvided is correct or not

    for( int i = 0; i < i+1; i++)
    {

        if( argc == 2)
        {
            return 1;
        }

        else
        {
            printf("Usage: ./caesar key\n");

            return 0;
        }

        }


    //Check for the charcters present inside argv[] if they are digits or not
    for(int i = 0; i<i+1 ; i++)
    {
        if(only_digits(argv[i]))
        {
            printf("Usage: ./caesar key\n");
            return 1;
        }

        else
        {
            return 0;
        }
    }

    //convert arg[1] from string to an int

    //Prompt user for a plaintext

    //if the character is a letter rotate it with the key
}

bool only_digits(string s)
{
    for( int i = 0, len = strlen(s); i<len; i++)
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
}