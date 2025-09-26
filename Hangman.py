stages = [r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
''', r'''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''', r'''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''', r'''
  +---+
  |   |
      |
      |
      |
      |
=========
''']

import random
def get_word():
    try:
        with open ('words.txt','r') as f:
            wrods_list = f.read().splitlines()
        return random.choice(wrods_list)
    except FileNotFoundError:
        print("words.txt not found. please add a wrod list file in the same folder.")
        exit()

def hangman():
    chosen_word = get_word()
    display = ["_"] *len(chosen_word)
    gussed_letters = set ()
    end_of_lop = False
    lives = 6
    print("\n---------WELCOME HANG MAN GAME---------\n")
    print("Guess the word:-",''.join(display))
    print(f"Lives:{lives}")

    while not end_of_lop:
        guess= input("guess a letter:").lower()
        if guess in gussed_letters:
            print(f"you all ready gussed '{guess}'. Try a different letter. ")
            continue
        else:
            gussed_letters.add(guess)
            
        if guess not in chosen_word:
         lives -=1

         for index ,char in enumerate(chosen_word):
            if char == guess:
                display[index] = guess
        print(''.join(display)) 
        print(f"Lives:{lives}")
        print(stages[6-lives])       

        if "_" not in display:
         print("You win !")
        end_of_lop = True
    
        if lives == 0:
          print("You Lose")
        print(f"The word was:{chosen_word}")
        end_of_lop = True
    
while True :
    ask = input("Do you want to play HANG MAN? (y/n):").lower()
    if ask in ('y','yes'):
        hangman()
    elif  ask in ('n','no'):
        print("progarm EXIST Sucessfull")
        break
    else:
        print("invalid input.please enter 'y'or 'n'.")

    
