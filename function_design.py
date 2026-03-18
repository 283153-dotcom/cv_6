def analyze_password(password,
                     min_length=8,
                     require_digit=True,
                     require_upper=True,
                     require_symbol=False,
                     banned_words=None):
    is_strong=True
    correct_rules=0
    rules=5
    symbols=["!","@","#","$","%","^","&","*","(",")","-","_","=","+","[","]","{","}",";",":",",",".""?"]
    for n in password:
        if n.isdigit():
            require_digit=True
        else:
            require_digit=False
        if n.isupper():
            require_upper=True
        else:
            require_upper=False
        if n in symbols:
            require_symbol=True


    if len(password)<min_length:
        is_strong=False
    else:
        correct_rules +=1
    if require_digit:
        correct_rules +=1
    else:
        is_strong=False
    if require_upper:
        correct_rules += 1
    else:
        is_strong=False
    if require_symbol:
        is_strong=True
    else:
        is_strong=False





