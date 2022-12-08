#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[])
{
    //Open memory card
    //Repeat until end of card (starts with 0xff 0xd8 0xff 0xe0..)
        //Read 512 bytes into a buffer
        //If start of a new JPEG file
            //If first JPEG (000.jpg)
            //else (n+1.jpg)
        //if already found JPEG
    //Close any remaining files
}