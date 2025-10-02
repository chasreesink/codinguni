"""
File:   simple_encoding.py
Author: Chas Reesink (c.l.reesink@rug.nl)

Description:
    A simple form of encoding that is achieved by replacing every alphabetic character in a given text
by another character.
"""
mapping = input()
text = input()
result = ""
for ch in text:
    if ch.isalpha():
        idx = ord(ch.lower()) - ord("a")
        mapped = mapping[idx]
        if mapped.isalpha():
            if ch.isupper():
                result += mapped.upper()
            else:
                result += mapped.lower()
        else:
            result += mapped
    else:
        result += ch
print(result)


