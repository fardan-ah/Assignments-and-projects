#include <cs50.h>
#include <stdio.h>

int main(void)
{
   long int number= get_long("Number: ");
    int last_digit= number % 10;
    printf("last digit: %i\n", last_digit);

    long int slast=last_digit-number;
    printf("slast digit: %li\n", slast);
    



    // if(number>=340000000000000 || number>=370000000000000)
    // {
    //     printf("AMEX\n");
    // }
    // else if(number>=5100000000000000 ||number>=5200000000000000 ||number>=5300000000000000 ||number>=5400000000000000|| number>=5500000000000000 )
    // {
    //     printf("MASTERCARD\n");
    // }
    // else if(number>=4000000000000 || number>=4000000000000000)
    // {
    //     printf("VISA\n");
    // }
    // else
    // {
    //     printf("INVALID\n");
    // }
}