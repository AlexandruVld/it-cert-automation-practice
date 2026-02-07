#!/usr/bin/env python3

import re

def validate_user(username, minlen):

    # Username Rules:
    # 1. Username must have a minimum length.
    # 2. Username can only use letters, numbers, dots and underscores.
    # 3. Username can't begin with a number.
    # 4. Username must begin with a letter.

    # Variable `not_min_legth` returns true if username does not have the minimum length.
    not_min_legth = len(username) < minlen
    # Variable `validate_characters` returns None if the username does not contain the required characters.
    validate_characters = re.match('^[a-z0-9._]*$', username) 
    # Variable `begins_with_number` is true if username begins with a number.
    begins_with_number = username[0].isnumeric()
    # Variable `begins_with_letter` is true if username begins with a letter.
    begins_with_letter = username[0].isalpha()
    

    """Checks if the received username matches the required conditions."""
    if type(username) != str:
        raise TypeError("username must be a string")
    if minlen < 1:
        raise ValueError("minlen must be at least 1")
    
    # Checking if any of the Username Rules: 1,2,3 and 4 are false.
    if not_min_legth or not validate_characters or not begins_with_letter or begins_with_number:
        return False
    
    return True

print(validate_user("blue.kale", 3)) # True
print(validate_user(".blue.kale", 3)) # Currently True, should be False
print(validate_user("red_quinoa", 4)) # True
print(validate_user("_red_quinoa", 4)) # Currently True, should be False
