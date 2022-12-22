// Implements a dictionary's functionality

#include <ctype.h>
#include <stdbool.h>

#include "dictionary.h"

// Represents a node in a hash table
typedef struct node
{
    char word[LENGTH + 1];
    struct node *next;
}
node;

// TODO: Choose number of buckets in hash table
const unsigned int N = 26;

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
    // TODO: Improve this hash function
    int first = 0;
    int second = 0;
    int third = 0;

    for (int i = 0; i < ; i++)
    {
        if (word[first] == A && (word[second] >= 97 || word[second] <= 122) && (word[third] >= 97 || word[third] <= 122))
        {
            return toupper(word[0]) - 'A';
        }
        else
        {
            first++;
            second++;
            third++;
        }
    }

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
    char read_d[45];
    const char *tmp_word;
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
        tmp_word = strcpy(n->word, read_d[45]);

        //hash word to obtain a hash value
        tmp += hash(tmp_word);

        //Insert node into hash table at that location
        n->next = table[tmp];
        table[tmp]->word = tmp_word;
        table[tmp]->next = NULL;

    }

    return false;
}

// Returns number of words in dictionary if loaded, else 0 if not yet loaded
unsigned int size(void)
{
    // TODO
    return 0;
}

// Unloads dictionary from memory, returning true if successful, else false
bool unload(void)
{
    // TODO
    return false;
}
