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

//Number of words
long int no_of_words = 0;

// TODO: Choose number of buckets in hash table
const unsigned int N = 15625;

// Hash table
node *table[N];

// Returns true if word is in dictionary, else false
bool check(const char *word)
{
    // TODO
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
    if (f != NULL)
    {
        return false;
    }

    //Read strings from file one at a time
    char read_d[46];
    char *tmp_word;
    unsigned int tmp = 0;
    long int *Pno_of_words = no_of_words;

    while (fscanf(f, "%s", read_d) != EOF)
    {
        Pno_of_words++;
        //Create a new node for each word
        node *n = malloc(sizeof(node));

        //Check if there is space left in memory for malloc
        if (n == NULL)
        {
            return false;
        }

        //Copy word into node
        tmp_word = strcpy(n->word, &read_d[46]);

        //hash word to obtain a hash value
        tmp += hash(tmp_word);

        //Insert node into hash table at that location
        n->next = table[tmp];
        free(n);
    }


    fclose(f);
    return true;
}

// Returns number of words in dictionary if loaded, else 0 if not yet loaded
unsigned int size(void)
{
    long int size = 0;
    for (long int i = 0; i < 143091; i++)
    {
        if (table[]->next != NULL)
        {
            size++;
        }

        else
        {
            return size;
        }
    }
}

// Unloads dictionary from memory, returning true if successful, else false
bool unload(void)
{
    // TODO
    //Hash word to obtain a hash value
    //Access linked list at that index in the hash table
    //traverse linked list ,looking for the word (strcasecmp)
    return false;
}
