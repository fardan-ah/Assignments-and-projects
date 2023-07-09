import csv
import sys


def main():

    # TODO: Check for command-line usage
    if len(sys.argv) != 3:
        sys.exit("Usage: python dna.py FILENAME TEXTFILE")

    # TODO: Read database file into a variable
    databases = []
    with open(sys.argv[1]) as csvfile:
        reader = csv.DictReader(csvfile)
        # Make STRs from string to integer form
        for name in reader:
            name["AGATC"] = int(name["AGATC"])
            name["AATG"] = int(name["AATG"])
            name["TATC"] = int(name["TATC"])
            databases.append(name)

    # TODO: Read DNA sequence file into a variable
    with open(sys.argv[2]) as textfile:
        dna_sequence = textfile.read()

    # TODO: Find longest match of each STR in DNA sequence
    data_bases = []
    name["AGATC"] = longest_match(sys.argv[2], "AGATC")
    name["AATG"] = longest_match(sys.argv[2], "AATG")
    name["TATC"] = longest_match(sys.argv[2], "TATC")

    # TODO: Check database for matching profiles
    if data_bases["AGATC"] == database[1]:
        print(f"{databases[name]}")
    elif data_bases["AATG"] == database[2]:
        print(f"{databases[name]}")
    elif data_bases["TATC"] == database[3]:
        print(f"{databases[name]}")
    else:
        print("NO match")

    return


def longest_match(sequence, subsequence):
    """Returns length of longest run of subsequence in sequence."""

    # Initialize variables
    longest_run = 0
    subsequence_length = len(subsequence)
    sequence_length = len(sequence)

    # Check each character in sequence for most consecutive runs of subsequence
    for i in range(sequence_length):

        # Initialize count of consecutive runs
        count = 0

        # Check for a subsequence match in a "substring" (a subset of characters) within sequence
        # If a match, move substring to next potential match in sequence
        # Continue moving substring and checking for matches until out of consecutive matches
        while True:

            # Adjust substring start and end
            start = i + count * subsequence_length
            end = start + subsequence_length

            # If there is a match in the substring
            if sequence[start:end] == subsequence:
                count += 1

            # If there is no match in the substring
            else:
                break

        # Update most consecutive matches found
        longest_run = max(longest_run, count)

    # After checking for runs at each character in seqeuence, return longest run found
    return longest_run


main()
