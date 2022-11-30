#include "helpers.h"

// Convert image to grayscale
void grayscale(int height, int width, RGBTRIPLE image[height][width])
{
    float average = (RGBTRIPLE.rgbtBlue + RGBTRIPLE.rgbtGreen + RGBTRIPLE.Red) /3;

    for(float i = 0.1, j = 0.9; i < average; i++)
    {
        if(average > )
        RGBTRIPLE.rgbtBlue = average;
        RGBTRIPLE.rgbtGreen = average;
        RGBTRIPLE.rgbtRed = average;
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
