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

            //Rounding off to the nearest integer
            for (float f = 0; f < average + 1; f++)
            {
                if (average >= f + .5 && average <= f + .9)
                {
                    image[i][j].rgbtBlue = average + 1;
                    image[i][j].rgbtGreen = average + 1;
                    image[i][j].rgbtRed = average + 1;
                    break;
                }

                else
                {
                    image[i][j].rgbtBlue = average;
                    image[i][j].rgbtGreen = average;
                    image[i][j].rgbtRed = average;
                    break;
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

            //Rounding of to the nearest integer
            for (float f = 0; f < sepiaRed + 1 || sepiaGreen + 1 || sepiaBlue + 1; f++)
            {
                if (sepiaRed >= f + .5 && sepiaRed <= f + .9)
                {
                    sepiaRed++;
                    break;
                }
            }
            for (float f = 0; f < sepiaGreen + 1; f++)
            {
                if (sepiaGreen >= f + .5 && sepiaGreen <= f + .9)
                {
                    sepiaGreen++;
                    break;
                }
            }
            for (float f = 0; f < sepiaBlue + 1; f++)
            {
                if (sepiaBlue >= f + .5 && sepiaBlue <= f + .9)
                {
                    sepiaBlue++;
                    break;
                }
            }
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
