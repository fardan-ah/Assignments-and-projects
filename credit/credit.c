#include <cs50.h>
#include <stdio.h>

int main(void)
{
   long int number= get_long("Number: ");
    if(number==4)
    {
        printf("VISA\n");
    }
    else{
        printf("VISaa\n");
    }
}