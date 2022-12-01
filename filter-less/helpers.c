#include "helpers.h"

// Convert image to grayscale
void grayscale(int height, int width, RGBTRIPLE image[height][width])
{


    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            //finding the average of Red,Green and blue
            int average = (image[i][j].rgbtBlue + image[i][j].rgbtGreen + image[i][j].rgbtRed)/3;

            //Rounding of to the nearest integer
            for (float i = 0; i < average + 1; i++)
            {
                if (average >= i && average <= i + .4)
                {
                    //Equating all the values to the average value
                    image[i][j].rgbtBlue = average;
                    image[i][j].rgbtGreen = average;
                    image[i][j].rgbtRed = average;
                }
                if (average >= i + .5 && average <= i + .9)
                {
                    //Equating all the values to the average value
                    image[i][j].rgbtBlue = average + 1;
                    image[i][j].rgbtGreen = average + 1;
                    image[i][j].rgbtRed = average + 1;
                }
            }


        }
    }
    return;
}

// Convert image to sepia
void sepia(int height, int width, RGBTRIPLE image[height][width])
{
    int sepiaRed,sepiaGreen,sepiaBlue;
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            //Using sepia algorithm
            sepiaRed = .393 * image[i][j].rgbtRed + .769 * image[i][j].rgbtGreen + .189 * image[i][j].rgbtBlue;
            sepiaGreen = .349 * image[i][j].rgbtRed + .686 * image[i][j].rgbtGreen + .168 * image[i][j].rgbtBlue;
            sepiaBlue = .272 * image[i][j].rgbtRed + .534 * image[i][j].rgbtGreen + .131 * image[i][j].rgbtBlue;

            //Equating all the values to the algorithmic value
            image[i][j].rgbtBlue = sepiaBlue;
            image[i][j].rgbtGreen = sepiaGreen;
            image[i][j].rgbtRed = sepiaRed;
        }
    }
    return;
}

// Reflect image horizontally
void reflect(int height, int width, RGBTRIPLE image[height][width])
{
    return;
}

// Blur image
void blur(int height, int width, RGBTRIPLE image[height][width])
{
    return;
}
