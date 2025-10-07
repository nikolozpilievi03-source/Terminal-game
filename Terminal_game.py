import time
import random
import sys

print('Hi')
time.sleep(1.5)
print('Welcome to your new Adventure')
time.sleep(1.5)
name = input('Enter your Character name : ')
time.sleep(1.5)
print(f'{name} : Enters the world!')

time.sleep(1.5)
print('You wake up in a forest.')
time.sleep(1.5)
print('In front of you are two paths!')
time.sleep(1.5)
action = input('Choice is Yours(left/right):')

player_hp=70
enemy_hp=80

if action == 'left' or action == 'Left':
    print('Walking')
    time.sleep(1.5)
    print(f'{name} hears noise')
    time.sleep(1.5)
    print('You just encountered an wounded enemy !!!')
    
    while player_hp > 0 and enemy_hp > 0:
     print("1. Attack")
     print("2. Heal")
     print(f'(You will deal 30-50 damage if you attack)')
     print(f'(You will heal 15-25 HP if you heal)')
     
     choice = input('Choose your action: ')
     
     if choice == '1':
        dmg = random.randint(30, 50)
        enemy_hp -= dmg
        print(f'You strike the enemy for {dmg} damage!')
     elif choice == "2":
         heal = random.randint(15, 25)
         player_hp += heal
         print(f'You heal yourself for {heal} HP!')
     else:
        print('Invalid action. You hesitate...')
     time.sleep(1.5)    
     if enemy_hp > 0:
        enemy_dmg = random.randint(25, 40)
        print(f'The enemy attacks you for {enemy_dmg} damage!')
        player_hp -= enemy_dmg

     print(f'Your HP: {player_hp}')
     print(f'Enemy HP: {enemy_hp}')

    if player_hp <= 0:
     print('You have been defeated...')
     time.sleep(1.5)
     print('💀 GAME OVER 💀')
    elif enemy_hp <= 0:
     print('You won the battle!')
     time.sleep(1.5)
     print('Great Success !!!')
     print('   You BEAT the Game !!!')
     sys.exit()
    else:
      print('You stand still, unable to decide. The forest grows darker...')
      time.sleep(1.5)
      print('GAME OVER')
      sys.exit()

    
        
fellow = 'ტახმაგიდო'   
if action == 'right':
    print('Walkin')
    time.sleep(1.5)
    print(f'{name} stambles upon the Fellow soldier.')
    time.sleep(1.5)
    print(f'You finally made it," {fellow} says. "Follow me — we’re safe here."')
    time.sleep(3)
    print('You follow him through the forest...')
    time.sleep(2)
    print('He stops suddenly.')
    time.sleep(2)
    print('Before you can react, he draws a hidden dagger!')
    time.sleep(2.5)
    print('💀 You have been betrayed and executed by the assassin in disguise.')
    time.sleep(1.5)
    print('GAME OVER')
    sys.exit()
else:
    print("You stand still, unable to decide. The forest grows darker...")
    time.sleep(1.5)
    print('GAME OVER')
    sys.exit()

    







