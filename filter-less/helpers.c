#include "helpers.h"
#include<stdlib.h>

int corners (int height, int width, RGBTRIPLE image[height][width]);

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
            for (float f = 0; f < sepiaRed + 1 && sepiaGreen + 1 && sepiaBlue + 1; f++)
            {
                if (sepiaRed >= f + .5 && sepiaRed <= f + .9)
                {
                    sepiaRed++;
                    sepiaGreen++;
                    sepiaBlue++;
                    break;
                }
            }

            //Checking if the colour values are greater than 255
            if(sepiaRed > 255)
            {
                sepiaRed = 255;
            }

            if(sepiaGreen > 255)
            {
                sepiaGreen = 255;
            }

            if(sepiaBlue > 255)
            {
                sepiaBlue = 255;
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
    int max;
    int mid = width /2;

    //Swaping left corner pixel colour with right corner
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < mid; j++)
        {
            //Using temp for the swaps
            RGBTRIPLE temp;
            max = width - j;

            temp = image[i][j];
            image[i][j] = image[i][max];
            image[i][max] = temp;
        }
    }
    return;
}

// Blur image
void blur(int height, int width, RGBTRIPLE image[height][width])
{
    RGBTRIPLE copy[height][width];

    //first checking for the corners and copying it in the copy array
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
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
            if (i == 0 && j == width)
            {
                copy[i][j].rgbtBlue = (image[i][j].rgbtBlue + image[i][j - 1].rgbtBlue +
                                        image[i + 1][j].rgbtBlue + image[i + 1][j + 1].rgbtBlue)/4;

                copy[i][j].rgbtGreen = (image[i][j].rgbtGreen + image[i][j - 1].rgbtGreen +
                                        image[i + 1][j].rgbtGreen + image[i + 1][j + 1].rgbtGreen)/4;

                copy[i][j].rgbtRed = (image[i][j].rgbtRed + image[i][j - 1].rgbtRed +
                                        image[i + 1][j].rgbtRed + image[i + 1][j + 1].rgbtRed)/4;
            }

            //Bottom left corner
            if (i == height && j == 0)
            {
                copy[i][j].rgbtBlue = (image[i][j].rgbtBlue + image[i][j + 1].rgbtBlue +
                                        image[i - 1][j + 1].rgbtBlue + image[i - 1][j].rgbtBlue)/4;

                copy[i][j].rgbtGreen = (image[i][j].rgbtGreen + image[i][j + 1].rgbtGreen +
                                        image[i - 1][j + 1].rgbtGreen + image[i - 1][j].rgbtGreen)/4;

                copy[i][j].rgbtRed = (image[i][j].rgbtRed + image[i][j + 1].rgbtRed +
                                        image[i - 1][j + 1].rgbtRed + image[i - 1][j].rgbtRed)/4;
            }

            //Bottom right corner
            if (i == height && j == width)
            {
                copy[i][j].rgbtBlue = (image[i][j].rgbtBlue + image[i][j - 1].rgbtBlue +
                                        image[i - 1][j].rgbtBlue + image[i - 1][j - 1].rgbtBlue)/4;

                copy[i][j].rgbtGreen = (image[i][j].rgbtGreen + image[i][j - 1].rgbtGreen +
                                        image[i - 1][j].rgbtGreen + image[i - 1][j - 1].rgbtGreen)/4;

                copy[i][j].rgbtRed = (image[i][j].rgbtRed + image[i][j - 1].rgbtRed +
                                        image[i - 1][j].rgbtRed + image[i - 1][j - 1].rgbtRed)/4;
            }
        }
    }

    //Checking for the edges
    for (int i = 0; i < height; i++)
    {
        for (int j = 0; j < width; j++)
        {
            //Top edge
            if (i == 0 && j > 0 && j < width)
            {
                image[i][j].rgbtBlue = (image[i][j].rgbtBlue + image[i][j + 1].rgbtBlue + image[i + 1][j + 1].rgbtBlue +
                                        image[i + 1][j].rgbtBlue + image[i + 1][j - 1].rgbtBlue + image[i][j - 1].rgbtBlue)/5;

                image[i][j].rgbtGreen = (image[i][j].rgbtGreen + image[i][j + 1].rgbtGreen + image[i + 1][j + 1].rgbtGreen +
                                        image[i + 1][j].rgbtGreen + image[i + 1][j - 1].rgbtGreen + image[i][j - 1].rgbtGreen)/5;

                image[i][j].rgbtRed = (image[i][j].rgbtRed + image[i][j + 1].rgbtRed + image[i + 1][j + 1].rgbtRed +
                                        image[i + 1][j].rgbtRed + image[i + 1][j - 1].rgbtRed + image[i][j - 1].rgbtRed)/5;
            }

            //Bottom edge
            if (i == height && j > 0 && j < width)
            {
                image[i][j].rgbtBlue = (image[i][j].rgbtBlue + image[i][j + 1].rgbtBlue + image[i - 1][j + 1].rgbtBlue +
                                        image[i - 1][j].rgbtBlue + image[i - 1][j - 1].rgbtBlue + image[i][j - 1].rgbtBlue)/5;

                image[i][j].rgbtGreen = (image[i][j].rgbtGreen + image[i][j + 1].rgbtGreen + image[i - 1][j + 1].rgbtGreen +
                                        image[i + 1][j].rgbtGreen + image[i - 1][j - 1].rgbtGreen + image[i][j - 1].rgbtGreen)/5;

                image[i][j].rgbtRed = (image[i][j].rgbtRed + image[i][j + 1].rgbtRed + image[i - 1][j + 1].rgbtRed +
                                        image[i - 1][j].rgbtRed + image[i - 1][j - 1].rgbtRed + image[i][j - 1].rgbtRed)/5;
            }

            //Left edge
            if (i > 0 && i < height && j == 0)
            {
                image[i][j].rgbtBlue = (image[i][j].rgbtBlue + image[i + 1][j].rgbtBlue + image[i + 1][j + 1].rgbtBlue +
                                        image[i][j + 1].rgbtBlue + image[i - 1][j + 1].rgbtBlue + image[i - 1][j].rgbtBlue)/5;

                image[i][j].rgbtGreen = (image[i][j].rgbtGreen + image[i + 1][j].rgbtGreen + image[i + 1][j + 1].rgbtGreen +
                                        image[i][j + 1].rgbtGreen + image[i - 1][j + 1].rgbtGreen + image[i - 1][j].rgbtGreen)/5;

                image[i][j].rgbtRed = (image[i][j].rgbtRed + image[i + 1][j].rgbtRed + image[i + 1][j + 1].rgbtRed +
                                        image[i][j + 1].rgbtRed + image[i - 1][j + 1].rgbtRed + image[i - 1][j].rgbtRed)/5;
            }

            //Right edge
            if (i > 0 && i < height && j == width)
            {
                image[i][j].rgbtBlue = (image[i][j].rgbtBlue + image[i + 1][j].rgbtBlue + image[i + 1][j - 1].rgbtBlue +
                                        image[i][j - 1].rgbtBlue + image[i - 1][j - 1].rgbtBlue + image[i - 1][j].rgbtBlue)/5;

                image[i][j].rgbtGreen = (image[i][j].rgbtGreen + image[i + 1][j].rgbtGreen + image[i + 1][j - 1].rgbtGreen +
                                        image[i][j - 1].rgbtGreen + image[i - 1][j - 1].rgbtGreen + image[i - 1][j].rgbtGreen)/5;

                image[i][j].rgbtRed = (image[i][j].rgbtRed + image[i + 1][j].rgbtRed + image[i + 1][j - 1].rgbtRed +
                                        image[i][j - 1].rgbtRed + image[i - 1][j - 1].rgbtRed + image[i - 1][j].rgbtRed)/5;
            }
        }
    }

    return;
}

int corners (int height, int width, RGBTRIPLE image[height][width])
{
            if (i == 0 && j == 0)
            {
                copy[i][j].rgbtBlue = (image[i][j].rgbtBlue + image[i][j + 1].rgbtBlue +
                                        image[i + 1][j].rgbtBlue + image[i + 1][j + 1].rgbtBlue)/4;

                copy[i][j].rgbtGreen = (image[i][j].rgbtGreen + image[i][j + 1].rgbtGreen +
                                        image[i + 1][j].rgbtGreen + image[i + 1][j + 1].rgbtGreen)/4;

                copy[i][j].rgbtRed = (image[i][j].rgbtRed + image[i][j + 1].rgbtRed +
                                        image[i + 1][j].rgbtRed + image[i + 1][j + 1].rgbtRed)/4;

                return copy[i][j];
            }

            //Top right corner
            if (i == 0 && j == width)
            {
                copy[i][j].rgbtBlue = (image[i][j].rgbtBlue + image[i][j - 1].rgbtBlue +
                                        image[i + 1][j].rgbtBlue + image[i + 1][j + 1].rgbtBlue)/4;

                copy[i][j].rgbtGreen = (image[i][j].rgbtGreen + image[i][j - 1].rgbtGreen +
                                        image[i + 1][j].rgbtGreen + image[i + 1][j + 1].rgbtGreen)/4;

                copy[i][j].rgbtRed = (image[i][j].rgbtRed + image[i][j - 1].rgbtRed +
                                        image[i + 1][j].rgbtRed + image[i + 1][j + 1].rgbtRed)/4;

                return copy[i][j];
            }

            //Bottom left corner
            if (i == height && j == 0)
            {
                copy[i][j].rgbtBlue = (image[i][j].rgbtBlue + image[i][j + 1].rgbtBlue +
                                        image[i - 1][j + 1].rgbtBlue + image[i - 1][j].rgbtBlue)/4;

                copy[i][j].rgbtGreen = (image[i][j].rgbtGreen + image[i][j + 1].rgbtGreen +
                                        image[i - 1][j + 1].rgbtGreen + image[i - 1][j].rgbtGreen)/4;

                copy[i][j].rgbtRed = (image[i][j].rgbtRed + image[i][j + 1].rgbtRed +
                                        image[i - 1][j + 1].rgbtRed + image[i - 1][j].rgbtRed)/4;
            }

            //Bottom right corner
            if (i == height && j == width)
            {
                copy[i][j].rgbtBlue = (image[i][j].rgbtBlue + image[i][j - 1].rgbtBlue +
                                        image[i - 1][j].rgbtBlue + image[i - 1][j - 1].rgbtBlue)/4;

                copy[i][j].rgbtGreen = (image[i][j].rgbtGreen + image[i][j - 1].rgbtGreen +
                                        image[i - 1][j].rgbtGreen + image[i - 1][j - 1].rgbtGreen)/4;

                copy[i][j].rgbtRed = (image[i][j].rgbtRed + image[i][j - 1].rgbtRed +
                                        image[i - 1][j].rgbtRed + image[i - 1][j - 1].rgbtRed)/4;
            }
}
