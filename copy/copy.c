#include<stdio.h>

int main(void)
{
    int images[2][5];

    for (int i=0;i<2;i++)
    {
        for(int j=0; j<5;j++)
        {
            images[i][j] = get_int("Enter ");
        }
    }

    int temp = malloc(4);

            temp[0] = image[i][j].rgbtBlue;
            image[i][j].rgbtBlue = image[i][j - max].rgbtBlue;
            image[i][j - max].rgbtBlue = temp[0];

            temp[1] = image[i][j].rgbtGreen;
            image[i][j].rgbtGreen = image[i][j - max].rgbtGreen;
            image[i][j - max].rgbtGreen = temp[1];

            temp[2] = image[i][j].rgbtRed;
            image[i][j].rgbtRed = image[i][j - max].rgbtRed;
            image[i][j - max].rgbtRed = temp[2];

            free(temp);
}