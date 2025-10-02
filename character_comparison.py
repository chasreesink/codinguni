"""
File:   character_comparison.py
Author: Chas Reesink (c.l.reesink@student.rug.nl)

Description:
    This program checks whether the two characters are both vowels or both consonants, and whether
the two characters are the same or not.
"""
def character_comparison():
    c_one = input().lower()
    c_two = input().lower()
    vowels = "aeiouy"
    consonants = "bcdfghjklmnpqrstvwxz"
    if c_one == c_two:
        if c_one in vowels:
            print("SAME VOWEL")
        else:
            print("SAME CONSONANT")
    elif c_one in vowels and c_two in vowels:
            print("DIFFERENT VOWELS")
    elif c_one in consonants and c_two in consonants:
            print("DIFFERENT CONSONANTS")
    else:
        print("DIFFERENT CHARACTERS")
character_comparison()

