// Implements a dictionary's functionality

#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "dictionary.h"

// Represents a node in a hash table
typedef struct node
{
    char word[LENGTH + 1];
    struct node *next;
}
node;

// TODO: Choose number of buckets in hash table
const unsigned int N = 15625;

// Hash table
node *table[N];

// Returns true if word is in dictionary, else false
bool check(const char *word)
{
    // TODO
    //Hash word to obtain a hash value
    int index = hash(word);

    //Access linked list at that index in the hash table
    //traverse linked list ,looking for the word (strcasecmp)
        //start with cursor set to first item in linked list
        //Keep moving cursor until you get to NULL, checking each node for the word
    return false;
}

// Hashes word to a number
unsigned int hash(const char *word)
{
    int index = 0;

    // TODO: Improve this hash function
    if ((word[0] == 97) && (word[1] != 97))
    {
        index += (toupper(word[1]) - 'A' + 25) + toupper(word[2]) - 'A';
    }
    else if ((word[0] == 97) && (word[1] == 97))
    {
        index += toupper(word[3]) - 'A';
    }
    else if ((word[0] != 97) && (word[1] != 97) && (word[2] != 97))
    {
        index += (toupper(word[0]) - 'A' + 625) + (toupper(word[1]) - 'A' + 25) + toupper(word[2]) - 'A';
    }

    return index;
}

// Loads dictionary into memory, returning true if successful, else false
bool load(const char *dictionary)
{
    // TODO
    //Open dictionary file
    FILE *f = fopen(dictionary, "r");
    if (f == NULL)
    {
        printf("File error\n");
        return false;
    }

    //Read strings from file one at a time
    char *read_d = NULL;
    unsigned int tmp = 0;

    while (fscanf(f, "%s", read_d) != EOF)
    {
        //Create a new node for each word
        node *n = malloc(sizeof(node));

        //Check if there is space left in memory for malloc
        if (n == NULL)
        {
            return false;
        }

        //Copy word into node
        strcpy(n->word, read_d);

        //hash word to obtain a hash value
        tmp += hash(n->word);

        //assigning memory for the hash table
        if (table[tmp] == NULL)
        {
            table[tmp] = malloc(sizeof(node));
        }

        //Insert node into hash table at that location
        table[tmp] = n;
        n->next = table[tmp];

        free(n);
    }


    fclose(f);
    return true;
}

// Returns number of words in dictionary if loaded, else 0 if not yet loaded
unsigned int size(void)
{
//     for (long int j = 0; j <= N; j++)
//     {
//         for (long int i = 0; i != '\0' ; i++)
//         {
//             if (table[j]->word != NULL)
//             {
//                 size++;
//             }
//         }
//     }
   return 0;
}

// Unloads dictionary from memory, returning true if successful, else false
bool unload(void)
{
    // TODO

    return false;
}
