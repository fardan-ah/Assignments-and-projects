 # JOURNALIZER
    #### Video Demo:  <URL HERE>
    #### Description:

   ## About
    "Journlaizer" a programme that is designed to make the life of accountants easy by doing their work in just a couple of seconds.
    In simple words this programme converts a transaction list into journal entries.

   ## Journal entry
   A Journal is a book in which all the transactions of a business are recorded for the first time. The process of recording transactions in the journal is called journalising.

   Every transaction affects two accounts, one is debited and the other one is credited. ‘Debit’ (Dr.) and ‘Credit’ (Cr,) are the two terms or signs used to denote the financial effect of any transaction. Journal Book is maintained to have prime records for small firms. After preparing the journal book, the transactions are then posted to Ledger.

   ### How an accountant records business transactions into journals?
      step 1: Checks for the accounts that are related to that specific transaction
      step 2: Matches the accounting rule (Real, Personal, Nominal) and determine what is being debited (Dr) and credited (Cr)
      step 3: Notes down the observation in a table with four columns Date, Particulars, Debit, Credit

   ## Working of Programme
      step 1: Prompt user for a transaction list written in csv file
      step 2: Using the function determine_accounts() determines two accounts present per transaction using nlp (Natural language processing) libraries such as spacy
      step 3: