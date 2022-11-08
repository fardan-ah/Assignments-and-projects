#include <cs50.h>
#include <stdio.h>
#include <ctype.h>
#include <string.h>
int count_command(int c);
bool only_digits(string s);
char rotate(char c, int k);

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

    //convert arg[1] from string to an int
    int atoi(string argv[1]);

    //Prompt user for a plaintext
    string txt = get_string("plaintext: ");

    //if the character is a letter rotate it with the key
    printf("ciphertext: ");
    for(int i=0; i<i+1;i++)
    {
       printf("%c", rotate(txt[i], atoi(& argv[1])) );
    }
    return 0;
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
    // int len = strlen(s);
   for(int i=0, len = strlen(s); i<len; i++)
   {
        if(isdigit(s[i]))
        {
            i++
        }
   }

        if(i==strlen(s))
        {
            return true;
        }

        return false;
}

char rotate(char c, int k)
{
    if(isupper(c))
    {
        c = 'c' - 'A';
        c = ( (int) c + k) % 26;
    }
    if(islower(c))
    {
        c = 'c' - 'a';
        c = ( (int) c + k) % 26;
    }

    return c;
}