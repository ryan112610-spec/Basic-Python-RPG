Character_hp = 100
NPC_hp = 100
import random
dmg = random.randint(15, 20)
heal = random.randint(15, 20)
turn = 1
block = False

Character = input('What is your name?   ')

print(f'Welcome {Character}')
print("You've encountered an ogre")
print('The ogre lunges and you narrowly dodge drawing your sword')
while NPC_hp > 0 and Character_hp > 0:
            if turn == 1:
                action = input(""" What would you like to do?
                        1. Attack
                        2. Block
                        3. Heal
                            Select an option:   """)
    

                if action == '1':
                    dmg = random.randint(15, 20)
                    NPC_hp -= dmg
                    if NPC_hp > 0:
                        print(f"The ogre's health is now {NPC_hp}")
                elif action == '3':
                    heal = random.randint(5, 10)
                    Character_hp += heal
                    print(f'Your health is now {Character_hp}')
                elif action == '2':
                    block = True
                

            turn = 3 - turn 

            if NPC_hp > 0 and Character_hp > 0 and turn == 2:
                    print('The ogre attacks!')
                    NPC_action = 1

                    if NPC_action == 1:
                        dmg = random.randint(15, 20)
                        if block:
                            dmg = dmg // 2
                            print("You blocked half the damage!")
                        Character_hp -= dmg
                        if Character_hp > 0:
                            print(f'Your health is now {Character_hp}')
                        block = False
            turn = 3 - turn
if NPC_hp <= 0:
    print('You Won!')
elif Character_hp <= 0:
     print('You lost!')