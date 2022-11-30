#include "helpers.h"

// Convert image to grayscale
void grayscale(int height, int width, RGBTRIPLE image[height][width])
{
    float average = (RGBTRIPLE.rgbtBlue + RGBTRIPLE.rgbtGreen + RGBTRIPLE.Red) /3;

    for(float i = 0, j = 0.5; i < average; i++)
    {
        if(average > i && average < (i + 0.4))
        {
            RGBTRIPLE.rgbtBlue = average;
            RGBTRIPLE.rgbtGreen = average;
            RGBTRIPLE.rgbtRed = average;
        }
        
        if(average > j && average < (j + 0.5) )
        {
            RGBTRIPLE.rgbtBlue = average + 1;
            RGBTRIPLE.rgbtGreen = average + 1;
            RGBTRIPLE.rgbtRed = average + 1;
        }
    }

    return;
}

// Convert image to sepia
void sepia(int height, int width, RGBTRIPLE image[height][width])
{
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
