word = input("Enter a word: ")
character = input("Enter the character: ")
i = 0
while i < len(word):
    if character == word[i]:
        print(character, "found")
        break
    else:
        print(character, "not found")
    i += 1