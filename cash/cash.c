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
    int quarters = calculate_quarters(cents); //25
    cents = cents - quarters * 25;

    // Calculate the number of dimes to give the customer
    int dimes = calculate_dimes(cents); //10
    cents = cents - dimes * 10;

    // Calculate the number of nickels to give the customer
    int nickels = calculate_nickels(cents); //5
    cents = cents - nickels * 5;

    // Calculate the number of pennies to give the customer
    int pennies = calculate_pennies(cents); //1
    cents = cents - pennies * 1;

    // Sum coins
    int coins = quarters + dimes + nickels + pennies;

    // Print total number of coins to give the customer
    printf("%i\n", coins);
}

int get_cents(int n)
{
    do(
    n= get_int("Enter the number of cents:");
    ) while(n<=0);

    return n;
}

int calculate_quarters(int cents)
{

    if(cents=25){
        return 1;
        break;
    }
    if(cents>=26 && cents<=49){
        return 1;
        break;
    }
    if(cents>=50 && cents<=74){
        return 2;
        break;
    }
    if(cents>=75 && cents<=100){
        return 2;
        break;
    }
    return 0;
}

int calculate_dimes(int cents)
{
    if(cents=25){
        return 1;
        break;
    }
    if(cents>=26 && cents<=49){
        return 1;
        break;
    }
    if(cents>=50 && cents<=74){
        return 2;
        break;
    }
    return 0;
}

int calculate_nickels(int cents)
{
     if(cents=25){
        return 1;
        break;
    }
    if(cents>=26 && cents<=49){
        return 1;
        break;
    }
    if(cents>=50 && cents<=74){
        return 2;
        break;
    }
    return 0;
}

int calculate_pennies(int cents)
{
     if(cents=25){
        return 1;
        break;
    }
    if(cents>=26 && cents<=49){
        return 1;
        break;
    }
    if(cents>=50 && cents<=74){
        return 2;
        break;
    }
    return 0;
}
