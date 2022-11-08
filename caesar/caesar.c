#include <cs50.h>
#include <stdio.h>
#include <ctype.h>
#include <string.h>
#include <stdlib.h>


bool only_digits(string s);
char rotate(char c, int k);

int main(int argc, string argv[])
{
    //Check whether the command line prvided is correct or not
    if( argc != 2 )
    {
        printf("Usage: ./caesar key\n");
        return 1;
    }

    //Check for the charcters present inside argv[1] if they are digits or not
    if(only_digits(argv[1]) == false)
    {
        printf("Usage: ./caesar key\n");
        return 1;
    }

    //convert arg[1] from string to an int
    // int atoi(string argv[1]);

    //Prompt user for a plaintext
    string txt = get_string("plaintext: ");

    //if the character is a letter rotate it with the key
    printf("ciphertext: ");
    for(int i=0, len= strlen(txt); i<len;i++)
    {
       printf("%c", rotate(txt[i], atoi(argv[1])) );
    }
    printf("\n");
    return 0;
}

bool only_digits(string s)
{
    int i=0;
    int len = strlen(s);

   while(isdigit(s[i]) && i<len)
   {
    i++;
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
        c = c - 'A';
        c = ( c +  k ) ;
        c = c + 'A';
    }

    if(islower(c))
    {
        c = c - 'a';
        c = ( c +  k ) ;
        c = c + 'a';
    }

    return c;
}