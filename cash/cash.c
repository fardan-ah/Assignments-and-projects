#include <cs50.h>
#include <stdio.h>

int get_cents(void);
int calculate_quarters(int cents);
int calculate_dimes(int cents);
int calculate_nickels(int cents);
int calculate_pennies(int cents);

int main(void)
{
    // Ask how many cents the customer is owed
    int cents = get_cents();

    // Calculate the number of quarters to give the customer
    int quarters = calculate_quarters(cents);
    cents = cents - quarters * 25;

    // Calculate the number of dimes to give the customer
    int dimes = calculate_dimes(cents);
    cents = cents - dimes * 10;

    // Calculate the number of nickels to give the customer
    int nickels = calculate_nickels(cents);
    cents = cents - nickels * 5;

    // Calculate the number of pennies to give the customer
    int pennies = calculate_pennies(cents);
    cents = cents - pennies * 1;

    // Sum coins
    int coins = quarters + dimes + nickels + pennies;

    // Print total number of coins to give the customer
    printf("%i\n", coins);
    printf("q:%i\n", quarters);
    printf("d:%i\n", dimes);
    printf("n:%i\n", nickels);
}

int get_cents(void)
{
    int n;
    do{
        n= get_int("Change owed:");
    }while(n<=0);

    return n;
}

int calculate_quarters(int cents)
{
    int q=25, a=26, b=49;

    if(cents==25 || (cents>=a && cents<=b))
    {
        return 1;
    }
    for(int i=2;i<=cents/25;i++)
    {
        if(cents>=a-1+q && cents<=b+q)
        {
            return i++;
        }
        q=25+q;
    }
    return 0;
}

int calculate_dimes(int cents)//10
{
    int d=10, a=11, b=19;
   if(cents==10 || (cents>=11 && cents<=19))
   {
    return 1;
   }
   for(int i=2;i<cents/10;i++)
   {
    if(cents>=a-1+d && cents<=b+d)
    {
        return i++;
    }
    d=10+d;
   }

    return 0;
}

int calculate_nickels(int cents)//5
{
    int n=5, a=6, b=9;
    if(cents==5 || (cents>=6 && cents<=9))
    {
    return 1;
   }
   for(int i=2;i<cents/5;i++)
   {
    if(cents>=a-1+n && cents<=b+n)
    {
        return i++;
    }
    n=10+n;
   }


    return 0;
}

int calculate_pennies(int cents)//1
{
    for(int i=0; i<=cents; i++)
    {
        if(i==cents)
        {
            return i;
        }
    }

    return 0;
}
