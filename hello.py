word = input()        # the original word
new_word = ""         # start empty

for i in [1, 2, 4, 3, 0]:   # example index order
    new_word = new_word + word[i]

print(new_word)       # only final result
