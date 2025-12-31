word = input("Enter the word: ")
character = input("Enter a character: ")
for letter in word:
    if letter == character:
        print(character, "found")
        break
    else:
        print(character, "not found. The letter found is" , letter)