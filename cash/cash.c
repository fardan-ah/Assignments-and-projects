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

int calculate_dimes(int cents)//10
{
   if(cents=10){
    return 1;
    break;
   }
   if(cents>=11 && cents<=19){
    return 1;
    break;
   }
   if(cents>=20 && cents<=29){
    return 2;
    break;
   }
   if(cents>=20 && cents<=29){
    return 2;
    break;
   }
   if(cents>=30 && cents<=39){
    return 3;
    break;
   }
   if(cents>=40 && cents<=49){
    return 4;
    break;
   }
   if(cents>=50 && cents<=59){
    return 5;
    break;
   }
   if(cents>=60 && cents<=69){
    return 6;
    break;
   }
   if(cents>=70 && cents<=79){
    return 7;
    break;
   }
   if(cents>=80 && cents<=89){
    return 8;
    break;
   }
   if(cents>=90 && cents<=99){
    return 9;
    break;
   }

    return 0;
}

int calculate_nickels(int cents)//5
{
    if(cents=5){
    return 1;
    break;
   }
   if(cents>=6 && cents<=9){
    return 1;
    break;
   }
   if(cents>=10 && cents<=14){
    return 2;
    break;
   }
   if(cents>=15 && cents<=19){
    return 3;
    break;
   }
   if(cents>=20 && cents<=24){
    return 4;
    break;
   }
   if(cents>=25 && cents<=29){
    return 5;
    break;
   }
   if(cents>=30 && cents<=34){
    return 6;
    break;
   }
   if(cents>=35 && cents<=39){
    return 7;
    break;
   }
   if(cents>=40 && cents<=44){
    return 8;
    break;
   }
   if(cents>=45 && cents<=49){
    return 9;
    break;
   }
   if(cents>=50 && cents<=54){
    return 10;
    break;
   }
   if(cents>=55 && cents<=59){
    return 11;
    break;
   }
   if(cents>=60 && cents<=64){
    return 12;
    break;
   }
   if(cents>=65 && cents<=69){
    return 13;
    break;
   }
   if(cents>=70 && cents<=74){
    return 14;
    break;
   }
   if(cents>=75 && cents<=79){
    return 15;
    break;
   }
   if(cents>=80 && cents<=84){
    return 16;
    break;
   }
   if(cents>=85 && cents<=89){
    return 17;
    break;
   }
   if(cents>=90 && cents<=94){
    return 18;
    break;
   }
   if(cents>=95 && cents<=99){
    return 19;
    break;
   }

    return 0;
}

int calculate_pennies(int cents)//1
{
    int i=1;
    if(cents=i){
        return 1;
        break;
    }
    else{
        i++;
        cents= i
    }
    return 0;
}
