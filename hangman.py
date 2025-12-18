# creating a game hangman 

import random 
words=['mohith','lohith','divyadhar','shanmuk','kalyan','uday']
word=random.choice(words)

display=[]
for i in word:
    display.append('_')

guessed_letters=[]
print('🥳 HANGMAN GAME STARTED')
lives=6

while lives>0 and '_'  in display:
    print('\nword = ',' '.join(display))
    print('lives = ',lives)
    guess = input('enter a letter = ').lower()

    if guess in guessed_letters:
        print('\you already guessed it try another letter ')
        continue

    guessed_letters.append(guess)
    
    if guess in word:
        for i in range(len(word)):
            if word[i]==guess:
                display[i]=guess
        print('correct guess')
    else:
        print('wrong guess')
        lives-=1

if  '_' not in display:
    print('YOU WON 👀 THE GAME ')
    print(f"word = {word}")
else:
    print("💀 YOU LOST THE GAME ")
    print(f"actual word = {word}")

