#include<stdio.h>

int main(void)
{
    float num;
    printf("Enter:\n");
    scanf("%f", &num);
    for (float f = 0; f < num + 1; f++)
            {
                if (num >= f + .5 && num <= f + .9)
                {
                    num +=;
                    printf("Increment = %.3f", num);
                    break;
                }
            }

            printf("n increment = %.3f\n", num);
}