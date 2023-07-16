from project import determine_accounts, account_rule, get_POS_words

def test_determine_accounts():
    result1, result2 = determine_accounts("Purchased stationary")
    assert result1  == "Stationary a/c"
    assert result2 ==  "Cash a/c"

    result3, result4 = determine_accounts("Paid salaries")
    assert result3  == "Salaries a/c"
    assert result4 ==  "Cash a/c"

    result5, result6 = determine_accounts("Sold computers to HP company")
    assert result5 == "Computers a/c"
    assert result6 ==  "Hp a/c"

def test_account_rule():
    result1, result2 = account_rule("Stationary a/c", "Cash a/c", "purchased stationary")
    assert result1  == "Stationary a/c"
    assert result2 ==  "Cash a/c"

    result3, result4 = account_rule("Computers a/c", "HP a/c", "sold computers to HP company")
    assert result3  == "HP a/c"
    assert result4 == "Computers a/c"

def test_get_POS_words():
    verbs, nouns, prpnouns, adp = get_POS_words("Sold goods for cash to Andrew")
    assert verbs == ["sold"]
    assert nouns == ["goods", "cash"]
    assert prpnouns == ["andrew"]
    assert adp == ["for", "to"]