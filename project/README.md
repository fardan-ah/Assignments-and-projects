 # JOURNALIZER
    #### Video Demo:  https://youtu.be/Hgo9CMV51EY
    #### Description:

   ## About
    "Journlaizer" is a program designed to make the lives of accountants easier by completing their work in seconds.
    In simple words this programme converts a transaction list into journal entries.

   ## Journal entry
   A journal entry is a record or notation made in a journal, which is a chronological log or diary of financial transactions or events. In accounting, a journal entry is used to document the details of a financial transaction, such as the date, accounts involved, amounts, and a brief description of the transaction.

   Every transaction affects two accounts, one is debited and the other one is credited. ‘Debit’ (Dr.) and ‘Credit’ (Cr,) are the two terms or signs used to denote the financial effect of any transaction. After preparing the journal book, the transactions are then posted to Ledger.

   ### How an accountant records business transactions into journals?
      step 1: Checks for the accounts that are related to that specific transaction
      step 2: Matches the accounting rule (Real, Personal, Nominal) and determine what is being debited (Dr) and credited (Cr)
      step 3: Notes down the observation in a table with four columns Date, Particulars, Debit, Credit

   ## Working of Programme
      step 1: Prompts user for a transaction list written in csv file
      step 2: Using the function determine_accounts() determines two accounts present per transaction using nlp (Natural language processing) libraries such as spacy
      step 3: