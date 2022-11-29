// Modifies the volume of an audio file

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

// Number of bytes in .wav header
const int HEADER_SIZE = 44;

int main(int argc, char *argv[])
{
    // Check command-line arguments
    if (argc != 4)
    {
        printf("Usage: ./volume input.wav output.wav factor\n");
        return 1;
    }

    // Open files and determine scaling factor
    FILE *input = fopen(argv[1], "r");
    if (input == NULL)
    {
        printf("Could not open file.\n");
        return 1;
    }

    FILE *output = fopen(argv[2], "w");
    if (output == NULL)
    {
        printf("Could not open file.\n");
        return 1;
    }

    float factor = atof(argv[3]);

    // TODO: Copy header from input file to output file
    uint8_t[n];

    fread(&uint8_t[n], sizeof(uint8_t), 1, input);
    fwrite(&uint8_t[n], sizeof(uint8_t), 1, output);

    // TODO: Read samples from input file and write updated data to output file
    int16_t[n];

    while (fread(&int16_t[n], sizeof(int16_t), 1, input))
    {
        int16_t[n] = int16_t[n] * factor;
        fwrite(&int16_t[n], sizeof(int16_t), 1, output);
    }

    // Close files
    fclose(input);
    fclose(output);
}
