#include <ctype.h>
#include <cs50.h>
#include <stdio.h>
#include <string.h>

// Points assigned to each letter of the alphabet
int POINTS[] = {1, 3, 3, 2, 1, 4, 2, 4, 1, 8, 5, 1, 3, 1, 1, 3, 10, 1, 1, 1, 1, 4, 4, 8, 4, 10};

int compute_score(string word);

int main(void)
{
    // Get input words from both players
    string word1 = get_string("Player 1: ");
    string word2 = get_string("Player 2: ");

    // Score both words
    int score1 = compute_score(word1);
    int score2 = compute_score(word2);

    // TODO: Print the winner
}

int compute_score(string word)
{
    // TODO: Compute and return score for string
   /* 65 || 97 =POINTS[i]
    something + 32 gives capital letter
    and something - 32 gives a small letter*/

    string word = happY //word[4]
    word[0];
    n = strlen(word);

for(int i=0; i<n; i++)
 {
            if(islower(word[i]) || isupper(word[i]))
            {
            word[i]=POINTS[i];
            }
            else
            {
                word[i]==0;
            }
 }
 for(int i; i<n;i++)
 {
    int score= word[i]+word[i+1];
 }

}
