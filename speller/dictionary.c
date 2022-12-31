// Implements a dictionary's functionality

#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>

#include "dictionary.h"

// Represents a node in a hash table
typedef struct node
{
    char word[LENGTH + 1];
    struct node *next;
}
node;

//Count number of words
int no_of_words;

// TODO: Choose number of buckets in hash table
const unsigned int N = 16251;

// Hash table
node *table[N];

// Returns true if word is in dictionary, else false
bool check(const char *word)
{
    // TODO
    //Hash word to obtain a hash value
    int index = hash(word);

    //Access linked list at that index in the hash table
    node *cursor = table[index];

    //traverse linked list ,looking for the word (strcasecmp)
    while(cursor != NULL)
    {
        if (strcasecmp(cursor->word, word) == 0)
        {
            index = 0;
            return true;
        }

        else
        {
            cursor = cursor->next;
        }
    }

    index = 0;
    return false;
}

// Hashes word to a number
unsigned int hash(const char *word)
{
    int index = 0;

    // TODO: Improve this hash function
    //when the first letter is 'a' There is no need of adding 625
    if ((word[0] == 97) || (word[0] == 65))
    {
        if ((isspace(word[1]) == 0))
        {
            index += (toupper(word[0]) - 'A');
        }

        //when the second letter is 'a' There is no need of adding 25
        else if(word[1] == 97)
        {
            index += (toupper(word[2]) - 'A');
        }

       //when the second letter is not an 'a' There is a need of adding 25
        else if ((word[1] != 97))
        {
            index += ((toupper(word[1]) - 'A') * 25) + (toupper(word[2]) - 'A');
        }
    }

    //when the first letter is not an 'a' There is a need of adding 625
    else if ((word[0] != 97) && (word[0] != 65))
    {
        //when the second letter is 'a' There is a no need of adding 25
        if (word[1] == 97)
        {
            index += ((toupper(word[0]) - 'A') * 625) + (toupper(word[2]) - 'A');
        }

        //when the second letter is not an 'a' There is a need of adding 25
        else
        {
            index += ((toupper(word[0]) - 'A') * 625) + ((toupper(word[1]) - 'A') * 25) + (toupper(word[2]) - 'A');
        }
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
    char read_d[LENGTH  + 1];
    no_of_words = 0;

    while (fscanf(f, "%s", read_d) != EOF)
    {
        unsigned int tmp = 0;

        //Count no of words with each iteration
        no_of_words++;

        //Create a new node for each word
        node *n = malloc(sizeof(node));

        //Check if there is space left in memory for malloc
        if (n == NULL)
        {
            return false;
        }

        //Copy word into node
        strcpy(n->word, read_d);
        n->next = NULL;

        //hash word to obtain a hash value
        tmp += hash(n->word);

        //Insert node into hash table at that location
        if (table[tmp] == NULL)
        {
            table[tmp] = n;
        }

        else
        {
            n->next = table[tmp];
            table[tmp] = n;
        }

        tmp = 0;

    }
    fclose(f);
    return true;
}

// Returns number of words in dictionary if loaded, else 0 if not yet loaded
unsigned int size(void)
{

   return no_of_words;
}

// Unloads dictionary from memory, returning true if successful, else false
bool unload(void)
{
    // TODO
    int freee = 0;

    //Iterate over each the linked lists
    for (int i = 0; i < N; i++)
    {
        //Point tmp and cursor to the first node of hash table
        node *cursor = table[i];
        node *tmp = table[i];

        while (cursor != NULL)
        {
            cursor = cursor->next;
            free(tmp);
            tmp = tmp->next;

        }

        //Check if the hash table is free
        if (table[i] == NULL)
        {
            freee++;
        }

    }

    if ((freee + 1) == N)
    {
        free = 0;
        return true;
    }

    free = 0;
    return false;
}
