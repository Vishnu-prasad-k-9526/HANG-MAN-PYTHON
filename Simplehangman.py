import random
word_pool=["kitty","dog","teeth","sitting"]
print("WELCOME THE HANG MAN GAME")
word= random.choice(word_pool).upper()
encoded_word=list("_"*len(word))
guessed_letters = set()
max_wrong= 6
wrong_guesses = 0

while True:
    print("\nword:","".join (encoded_word))
    print(f"wrong gusseses:{wrong_guesses}/{max_wrong}")

    guess = input("Gueses a letter:"). strip().upper()
    
    if not guess.isalpha() or len(guess) != 1:
        print("please enter the single letter(A-Z).")
        continue
    if guess in guessed_letters:
        print("You all ready guessed that letter !")
        continue
    guessed_letters.add(guess)

    if guess in word:
        print(f"yes !{guess}is in the word.")
        for i in  range(len(word)):
            if word [i] == guess:
                encoded_word [i] = guess
    else :
        wrong_guesses += 1
        print(f"NO!{guess} is not in the word")
            
    if "_" not in encoded_word:
        print("\n Conguralitions ! you guessed correct word:",word)
        break
    elif wrong_guesses >=max_wrong:
        print("/n Game over ! the word was :", word)
        break
    else:
        print("Thank You.....")










