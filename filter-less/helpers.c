#include "helpers.h"
#include <stdlib.h>
#include <math.h>

// Convert image to grayscale
void grayscale(int height, int width, RGBTRIPLE image[height][width])
{
    float average;
    int rounded;

    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            //finding the average of Red,Green and blue
            average = (image[i][j].rgbtBlue + image[i][j].rgbtGreen + image[i][j].rgbtRed)/3;

            //Rounding off to the nearest integer
            rounded = (int) round(average);

            image[i][j].rgbtBlue = rounded;
            image[i][j].rgbtGreen = rounded;
            image[i][j].rgbtRed = rounded;
        }
    }

    return;
}

// Convert image to sepia
void sepia(int height, int width, RGBTRIPLE image[height][width])
{
    float sepiaRed,sepiaGreen,sepiaBlue;
    int rsepiaRed,rsepiaGreen,rsepiaBlue;

    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            //Using sepia algorithm
            sepiaRed = (.393 * image[i][j].rgbtRed) + (.769 * image[i][j].rgbtGreen) + (.189 * image[i][j].rgbtBlue);
            sepiaGreen = (.349 * image[i][j].rgbtRed) + (.686 * image[i][j].rgbtGreen) + (.168 * image[i][j].rgbtBlue);
            sepiaBlue = (.272 * image[i][j].rgbtRed) + (.534 * image[i][j].rgbtGreen) + (.131 * image[i][j].rgbtBlue);

            //Rounding of to the nearest integer
            rsepiaRed = (int) round(sepiaRed);
            rsepiaGreen = (int) round(sepiaGreen);
            rsepiaBlue = (int) round(sepiaBlue);

            //Checking if the colour values are greater than 255
            if(rsepiaRed > 255)
            {
                rsepiaRed = 255;
            }

            if(rsepiaGreen > 255)
            {
                rsepiaGreen = 255;
            }

            if(rsepiaBlue > 255)
            {
                rsepiaBlue = 255;
            }

            //Equating all the values to the algorithmic value
            image[i][j].rgbtBlue = rsepiaBlue;
            image[i][j].rgbtGreen = rsepiaGreen;
            image[i][j].rgbtRed = rsepiaRed;
        }
    }
    return;
}

// Reflect image horizontally
void reflect(int height, int width, RGBTRIPLE image[height][width])
{
    RGBTRIPLE temp;

    //Checking if there are even or odd pixels horizontally
    if (width % 2 == 0)
    {
        float sample_mid = width/2;
        int mid = (int) round(sample_mid);

         //Swaping left corner pixel colour with right corner
        for (int i = 0; i <= height; i++)
        {
            for (int j = 0; j <= mid; j++)
            {
                //Using temp for the swaps
                temp = image[i][j];
                image[i][j] = image[i][width - j];
                image[i][width - j] = temp;
            }
        }
    }

    else
    {
        int mid = width/2;
        //Swaping left corner pixel colour with right corner
        for (int i = 0; i <= height; i++)
        {
            for (int j = 0; j <= mid; j++)
            {
                //Using temp for the swaps
                temp = image[i][j];
                image[i][j] = image[i][width - j];
                image[i][width - j] = temp;
            }
        }
    }

    return;
}

// Blur image
void blur(int height, int width, RGBTRIPLE image[height][width])
{
    RGBTRIPLE copy[height][width];

    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
             //first checking for the corners and copying it in the copy array
            //Top left corner
            if (i == 0 && j == 0)
            {
                copy[i][j].rgbtBlue = (image[i][j].rgbtBlue + image[i][j + 1].rgbtBlue +
                                        image[i + 1][j].rgbtBlue + image[i + 1][j + 1].rgbtBlue)/4;

                copy[i][j].rgbtGreen = (image[i][j].rgbtGreen + image[i][j + 1].rgbtGreen +
                                        image[i + 1][j].rgbtGreen + image[i + 1][j + 1].rgbtGreen)/4;

                copy[i][j].rgbtRed = (image[i][j].rgbtRed + image[i][j + 1].rgbtRed +
                                        image[i + 1][j].rgbtRed + image[i + 1][j + 1].rgbtRed)/4;
            }

            //Top right corner
            else if (i == 0 && j == width)
            {
                copy[i][j].rgbtBlue = (image[i][j].rgbtBlue + image[i][j - 1].rgbtBlue +
                                        image[i + 1][j].rgbtBlue + image[i + 1][j + 1].rgbtBlue)/4;

                copy[i][j].rgbtGreen = (image[i][j].rgbtGreen + image[i][j - 1].rgbtGreen +
                                        image[i + 1][j].rgbtGreen + image[i + 1][j + 1].rgbtGreen)/4;

                copy[i][j].rgbtRed = (image[i][j].rgbtRed + image[i][j - 1].rgbtRed +
                                        image[i + 1][j].rgbtRed + image[i + 1][j + 1].rgbtRed)/4;
            }

            //Bottom left corner
            else if (i == height && j == 0)
            {
                copy[i][j].rgbtBlue = (image[i][j].rgbtBlue + image[i][j + 1].rgbtBlue +
                                        image[i - 1][j + 1].rgbtBlue + image[i - 1][j].rgbtBlue)/4;

                copy[i][j].rgbtGreen = (image[i][j].rgbtGreen + image[i][j + 1].rgbtGreen +
                                        image[i - 1][j + 1].rgbtGreen + image[i - 1][j].rgbtGreen)/4;

                copy[i][j].rgbtRed = (image[i][j].rgbtRed + image[i][j + 1].rgbtRed +
                                        image[i - 1][j + 1].rgbtRed + image[i - 1][j].rgbtRed)/4;
            }

            //Bottom right corner
            else if (i == height && j == width)
            {
                copy[i][j].rgbtBlue = (image[i][j].rgbtBlue + image[i][j - 1].rgbtBlue +
                                        image[i - 1][j].rgbtBlue + image[i - 1][j - 1].rgbtBlue)/4;

                copy[i][j].rgbtGreen = (image[i][j].rgbtGreen + image[i][j - 1].rgbtGreen +
                                        image[i - 1][j].rgbtGreen + image[i - 1][j - 1].rgbtGreen)/4;

                copy[i][j].rgbtRed = (image[i][j].rgbtRed + image[i][j - 1].rgbtRed +
                                        image[i - 1][j].rgbtRed + image[i - 1][j - 1].rgbtRed)/4;
            }

            //Checking for the edges and copying it in the copy array
            //Top edge
            else if (i == 0 && j > 0 && j < width)
            {
                copy[i][j].rgbtBlue = (image[i][j].rgbtBlue + image[i][j + 1].rgbtBlue + image[i + 1][j + 1].rgbtBlue +
                                        image[i + 1][j].rgbtBlue + image[i + 1][j - 1].rgbtBlue + image[i][j - 1].rgbtBlue)/6;

                copy[i][j].rgbtGreen = (image[i][j].rgbtGreen + image[i][j + 1].rgbtGreen + image[i + 1][j + 1].rgbtGreen +
                                        image[i + 1][j].rgbtGreen + image[i + 1][j - 1].rgbtGreen + image[i][j - 1].rgbtGreen)/6;

                copy[i][j].rgbtRed = (image[i][j].rgbtRed + image[i][j + 1].rgbtRed + image[i + 1][j + 1].rgbtRed +
                                        image[i + 1][j].rgbtRed + image[i + 1][j - 1].rgbtRed + image[i][j - 1].rgbtRed)/6;
            }

            //Bottom edge
            else if (i == height && j > 0 && j < width)
            {
                copy[i][j].rgbtBlue = (image[i][j].rgbtBlue + image[i][j + 1].rgbtBlue + image[i - 1][j + 1].rgbtBlue +
                                        image[i - 1][j].rgbtBlue + image[i - 1][j - 1].rgbtBlue + image[i][j - 1].rgbtBlue)/6;

                copy[i][j].rgbtGreen = (image[i][j].rgbtGreen + image[i][j + 1].rgbtGreen + image[i - 1][j + 1].rgbtGreen +
                                        image[i + 1][j].rgbtGreen + image[i - 1][j - 1].rgbtGreen + image[i][j - 1].rgbtGreen)/6;

                copy[i][j].rgbtRed = (image[i][j].rgbtRed + image[i][j + 1].rgbtRed + image[i - 1][j + 1].rgbtRed +
                                        image[i - 1][j].rgbtRed + image[i - 1][j - 1].rgbtRed + image[i][j - 1].rgbtRed)/6;
            }

            //Left edge
            else if (i > 0 && i < height && j == 0)
            {
                copy[i][j].rgbtBlue = (image[i][j].rgbtBlue + image[i + 1][j].rgbtBlue + image[i + 1][j + 1].rgbtBlue +
                                        image[i][j + 1].rgbtBlue + image[i - 1][j + 1].rgbtBlue + image[i - 1][j].rgbtBlue)/6;

                copy[i][j].rgbtGreen = (image[i][j].rgbtGreen + image[i + 1][j].rgbtGreen + image[i + 1][j + 1].rgbtGreen +
                                        image[i][j + 1].rgbtGreen + image[i - 1][j + 1].rgbtGreen + image[i - 1][j].rgbtGreen)/6;

                copy[i][j].rgbtRed = (image[i][j].rgbtRed + image[i + 1][j].rgbtRed + image[i + 1][j + 1].rgbtRed +
                                        image[i][j + 1].rgbtRed + image[i - 1][j + 1].rgbtRed + image[i - 1][j].rgbtRed)/6;
            }

            //Right edge
            else if (i > 0 && i < height && j == width)
            {
                copy[i][j].rgbtBlue = (image[i][j].rgbtBlue + image[i + 1][j].rgbtBlue + image[i + 1][j - 1].rgbtBlue +
                                        image[i][j - 1].rgbtBlue + image[i - 1][j - 1].rgbtBlue + image[i - 1][j].rgbtBlue)/6;

                copy[i][j].rgbtGreen = (image[i][j].rgbtGreen + image[i + 1][j].rgbtGreen + image[i + 1][j - 1].rgbtGreen +
                                        image[i][j - 1].rgbtGreen + image[i - 1][j - 1].rgbtGreen + image[i - 1][j].rgbtGreen)/6;

                copy[i][j].rgbtRed = (image[i][j].rgbtRed + image[i + 1][j].rgbtRed + image[i + 1][j - 1].rgbtRed +
                                        image[i][j - 1].rgbtRed + image[i - 1][j - 1].rgbtRed + image[i - 1][j].rgbtRed)/6;
            }

            //Pixels which are in 3x3
            else
            {
                copy[i][j].rgbtBlue = (image[i - 1][j - 1].rgbtBlue + image[i - 1][j].rgbtBlue + image[i - 1][j + 1].rgbtBlue + image[i][j - 1].rgbtBlue + image[i][j].rgbtBlue +
                                                       image[i][j + 1].rgbtBlue + image[i + 1][j - 1].rgbtBlue + image[i + 1][j].rgbtBlue + image[i + 1][j + 1].rgbtBlue)/9;

                copy[i][j].rgbtGreen = (image[i - 1][j - 1].rgbtGreen + image[i - 1][j].rgbtGreen + image[i - 1][j + 1].rgbtGreen + image[i][j - 1].rgbtGreen + image[i][j].rgbtGreen +
                                                       image[i][j + 1].rgbtGreen + image[i + 1][j - 1].rgbtGreen + image[i + 1][j].rgbtGreen + image[i + 1][j + 1].rgbtGreen)/9;

                copy[i][j].rgbtRed = (image[i - 1][j - 1].rgbtRed + image[i - 1][j].rgbtRed + image[i - 1][j + 1].rgbtRed + image[i][j - 1].rgbtRed + image[i][j].rgbtRed +
                                                       image[i][j + 1].rgbtRed + image[i + 1][j - 1].rgbtRed + image[i + 1][j].rgbtRed + image[i + 1][j + 1].rgbtRed)/9;
            }

            //copying the avg values from copy array into the image array
            image[i][j].rgbtBlue = copy[i][j].rgbtBlue;
            image[i][j].rgbtGreen = copy[i][j].rgbtGreen;
            image[i][j].rgbtRed = copy[i][j].rgbtRed;
        }
    }
    return;
}