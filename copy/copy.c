#include<stdio.h>
#include<cs50.h>

int main(void)
{
    int image[2][5];

    for (int i=0;i<2;i++)
    {
        for(int j=0; j<5;j++)
        {
            image[i][j] = get_int("Enter ");
            int temp[4];

            temp[0] = image[i][j];
            image[i][j] = image[i][j - 5];
            image[i][j - 5] = temp[0];

            temp[1] = image[i][j];
            image[i][j] = image[i][j - 5];
            image[i][j - 5] = temp[1];

            temp[2] = image[i][j];
            image[i][j] = image[i][j - 5];
            image[i][j - 5] = temp[2];
        }
    }



}