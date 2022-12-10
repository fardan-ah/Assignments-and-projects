#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>



int main(int argc, char *argv[])
{
    typedef uint8_t BYTE;
    BYTE BLOCK_SIZE = (BYTE) 512;


    //Check for argument
    if (argc != 2)
    {
        printf("Usage: ./recover IMAGE\n");
        return 1;
    }

    //Open memory card
    FILE *f = fopen(argv[1], "r");
    if (f == NULL)
    {
        printf("Could not open the provided file\n");
        return 1;
    }

    //Repeat until end of card
        //Read 512 bytes into a buffer
        int jpg_count = 0;
        char *file_name = NULL;
        BYTE *buffer = malloc(512*sizeof(BYTE));

        while (fread(buffer, 1, BLOCK_SIZE, f) == BLOCK_SIZE)
        {

            //If start of a new JPEG file
            if ((buffer[0] == 0xff) && (buffer[1] == 0xd8) &&
                (buffer[2] == 0xff) && ((buffer[3] & 0xf0) == 0xe0))
            {
                //If first JPEG (000.jpg)
                if(jpg_count == 0)
                {
                    sprintf(file_name, "%03i.jpg", jpg_count);
                    fwrite(buffer, 1, BLOCK_SIZE, img);
                    jpg_count++;
                }

                //else
                else
                {
                    fclose(img);
                    sprintf(file_name, "%03i.jpg", jpg_count);
                    fwrite(buffer, 1, BLOCK_SIZE, img);
                    jpg_count++;
                }

                FILE *img = fopen(file_name, "w");
            }

            //if already found JPEG
            else
            {
                fwrite(buffer, 1, BLOCK_SIZE, img);
            }
            free(buffer);
        }
    //Close any remaining files
    fclose(img);

}