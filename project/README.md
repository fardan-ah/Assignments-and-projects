 # JOURNALIZER
    #### Video Demo:  https://youtu.be/Hgo9CMV51EY
    #### Description:

## About
    "Journlaizer" is a program designed to make the lives of accountants easier by completing their work in seconds.
    In simple words this programme converts a transaction list into journal entries.

## Journal entry
   A journal entry is a record or notation made in a journal, which is a chronological log or diary of financial transactions or events. In accounting, a journal entry is used to document the details of a financial transaction, such as the date, accounts involved, amounts, and a brief description of the transaction.

   Every transaction affects two accounts, one is debited and the other one is credited. ‘Debit’ (Dr.) and ‘Credit’ (Cr,) are the two terms or signs used to denote the financial effect of any transaction.

   ### How an accountant records business transactions into journals?
      step 1: Checks for the accounts present in a transaction/statement
      step 2: Matches the accounting rule (Real, Personal, Nominal) and determines what is being debited (Dr) and credited (Cr)
      step 3: Notes down the observation in a table with four columns Date, Particulars, Debit, Credit

   ### Accounting rules
      Real: 'Debit' What comes in, 'Credit' What goes out.
      Personal: 'Debit' The reciever, 'Credit' The giver.
      Nominal: 'Debit' All expenses and losses, 'Credit' All income and gains.

## Working of Program
      step 1: Prompts user for a transaction list written in csv file if the user fails to provide a valid csv file one of these errors will be prompted:
      'FileNotFoundError' : if the file does not exist
      'InputError' : if the file is not in csv format
      'InputError' : if the user provides more than one file

      step 2: Function determine_accounts returns two accounts present per transaction using nlp (Natural language processing) libraries such as spacy. Proper nouns, Nouns and verbs from spacy are used to determine Names, Type of transaction taking place and product/Goods that is being sold or purchased.

      step 3: Function account_rule takes two account as input and returns the accounts one in the debit place and other in credit. It follows the accounting rules to place the accounts in debit and credit place

      step 4: Main function first shows an interface which includes the logo, than how it works, than some guidelines on making a valid csv file then it will start a loop in which user is asked for a csv file until user types 'exit'

## Other
   ### custom functions:
      function 1: 'typewriter_print' which when called prints as a typewriter using 'time' library
      function 2: 'check_cheques' as it is named checks if the payments is being made by cheque
      function 3: 'check_commands' rejects if files more than one is provided or if a non csv file is provided
      function 4: 'user_interface' print an interface starting wiht logo, How it works section, guideline section and prompting for a csv file
   ### Requirements:
      download links:
         spacy lib and en_core_web_sm
         tabulate lib
         tqdm lib
   ### Test_project:
      test functions 'determine_account', 'account_rule' and 'get_POS_words'