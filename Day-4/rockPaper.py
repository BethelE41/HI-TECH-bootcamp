# Rock, Paper, Scissor
import random
choice=int(input("What do you choose? Type 0 for Rock, 1 for paper or 2 for Scissors. "))
if(choice>=3):
    print("Invalid input,Try again!")
game_images=[r''' 
                     _    
               | |   
 _ __ ___   ___| | __
| '__/ _ \ / __| |/ /
| | | (_) | (__|   < 
|_|  \___/ \___|_|\_\

''', r'''
 _ __   __ _ _ __   ___ _ __ 
| '_ \ / _` | '_ \ / _ \ '__|
| |_) | (_| | |_) |  __/ |   
| .__/ \__,_| .__/ \___|_|   
| |         | |              
|_|         |_|              
    ''', r'''
          _                        
         (_)                       
 ___  ___ _ ___ ___  ___  _ __ ___ 
/ __|/ __| / __/ __|/ _ \| '__/ __|
\__ \ (__| \__ \__ \ (_) | |  \__ \
|___/\___|_|___/___/\___/|_|  |___/
                                   
                                   

    ''']

print(game_images[choice])


# if choice==0:
#     print()
# elif choice==1:
#     print()
# elif choice==2:
#     print()

computer_choice=random.randint(0,2)
print(game_images[computer_choice])


# if  computer_choice==0:
#     print(r''' 
#                      _    
#                | |   
#  _ __ ___   ___| | __
# | '__/ _ \ / __| |/ /
# | | | (_) | (__|   < 
# |_|  \___/ \___|_|\_\

# ''')
# elif  computer_choice==1:
#     print(r'''
#  _ __   __ _ _ __   ___ _ __ 
# | '_ \ / _` | '_ \ / _ \ '__|
# | |_) | (_| | |_) |  __/ |   
# | .__/ \__,_| .__/ \___|_|   
# | |         | |              
# |_|         |_|              
#     ''')
# elif  computer_choice==2:
#     print(r'''
#           _                        
#          (_)                       
#  ___  ___ _ ___ ___  ___  _ __ ___ 
# / __|/ __| / __/ __|/ _ \| '__/ __|
# \__ \ (__| \__ \__ \ (_) | |  \__ \
# |___/\___|_|___/___/\___/|_|  |___/
                                   
                                   

#     ''')

if(choice==computer_choice):
    print("No win, No lose!")
# elif(choice>=3 or computer_choice<0):
#     print("Invalid input,Try again!")
elif(choice==0 and computer_choice==1):
    print("You Lose 😥!")
elif(choice==1 and computer_choice==2):
    print("You Lose 😥!")
elif(choice==2 and computer_choice==1):
    print("You Win🏆")
elif(choice==0 and computer_choice==2):
    print("You Win🏆")
elif(choice==1 and computer_choice==0):
    print("You Win🏆")
elif(choice==2 and computer_choice==0):
    print("You Lose 😥!")

