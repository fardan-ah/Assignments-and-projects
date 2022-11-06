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
        printf("nOPE\n");
        return 0;

    }

    //convert arg[1] from string to an int
    // int atoi(argv[1]);

    //Prompt user for a plaintext
    // string t = get_string("plaintext: \n");
    //if the character is a letter rotate it with the key
    // for(int i=0; i<5;i++)
    // {
    //     string ciph= rotate(t[i],atoi)
    // }
}

int count_command(int c)
{
    if( argc == 2 )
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

        if(isdigit(s[0]))
        {
            return true;
        }
    return false;
}

int rotate(char c, int k)
{

        c = c + k;

    return c;
}