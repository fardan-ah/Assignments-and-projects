#include<stdio.h>

int main(void)
{
    int num;
    printf("Enter:\n");
    scanf("%i", &num);
    for (float f = 0; f < num + 1; f++)
            {
                if (num >= f + .5 && num <= f + .9)
                {
                    num++;
                    printf("Increment = %i", num);
                    break;
                }
            }

            printf("n increment = %i\n", num);
}