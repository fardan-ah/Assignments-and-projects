from project import determine_accounts, account_rule, get_POS_words

def test_deteremine_accounts():
	assert deteremine_accounts("Purchased stationary") == "Stationary a/c", "Cash a/c"
	assert deteremine_accounts("Paid salaries") == "Salaries a/c", "Cash a/c"
	assert determine_accounts("Sold computers to HP company") == "Computers a/c", "HP a/c"

def test_account_rule():
	assert account_rule("Stationary a/c", "Cash a/c", "purchase") == "Stationary a/c", "Cash a/c"
	assert account_rule("Computers a/c", "HP a/c", "sold") == "HP a/c", "Computers a/c"
