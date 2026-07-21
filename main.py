from rooms import create_room
import random

print("""
┏┓┏┓┏┓╋╋╋╋╋╋╋╋╋╋╋┏┓┏━━━┓╋╋╋╋╋╋╋╋┏┓
┃┃┃┃┃┃╋╋╋╋╋╋╋╋╋╋╋┃┃┃┏━┓┃╋╋╋╋╋╋╋┏┛┗┓
┃┃┃┃┃┣┳━━━┳━━┳━┳━┛┃┃┃╋┃┣┓┏┳━━┳━┻┓┏┛
┃┗┛┗┛┣╋━━┃┃┏┓┃┏┫┏┓┃┃┃╋┃┃┃┃┃┃━┫━━┫┃
┗┓┏┓┏┫┃┃━━┫┏┓┃┃┃┗┛┃┃┗━┛┃┗┛┃┃━╋━━┃┗┓
╋┗┛┗┛┗┻━━━┻┛┗┻┛┗━━┛┗━━┓┣━━┻━━┻━━┻━┛
╋╋╋╋╋╋╋╋╋╋╋╋╋╋╋╋╋╋╋╋╋╋┗┛""")
print("By Payton Brennan and Akhil Kancherla")
def game_over():    
    print("Game Over")
    print(r"""
           _..--""---.
          /           ".
          `            l
          |'._  ,._ l/"\
          |  _J<__/.v._/
           \( ,~._,,,,-)
            `-\' \`,,j|
               \_,____J
          .--.__)--(__.--.
         /  `-----..--'. j
         '.- '`--` `--' \\
        //  '`---'`  `-' \\
       //   '`----'`.-.-' \\
     _//     `--- -'   \' | \________
    |  |         ) (      `.__.---- -'\
     \7          \`-(               74\\\
     ||       _  /`-(               l|//7__
     |l    ('  `-)-/_.--.          f''` -.-"|
     |\     l\_  `-'    .'         |     |  |
     llJ   _ _)J--._.-('           |     |  l
     |||( ( '_)_  .l   ". _    ..__I     |  L
     ^\\\||`'   "   '"-. " )''`'---'     L.-'`-.._
          \ |           ) /.              ``'`-.._``-.
          l l          / / |                      |''|
           " \        / /   "-..__                |  |
           | |       / /          1       ,- t-...J_.'
           | |      / /           |       |  |
           J  \  /"  (            l       |  |
           | ().'`-()/            |       |  |
          _.-"_.____/             l       l.-l
      _.-"_.+"|                  /        \.  \
/"\.-"_.-"  | |                 /          \   \
\_   "      | |                1            | `'|
  |ll       | |                |            i   |
  \\\       |-\               \j ..          L,,'. `/
 __\\\     ( .-\           .--'    ``--../..'      '-..
   `'''`----
""")
    
def heal():
    if player["potions"] > 0:
        player["potions"] -= 1
        player["health"] += 5
        print("You used a potion and restored 5 health.")
    else:
        print("You have run out of potions.")

def start_combat():
    creatures = ["piglin", "troll", "cave spider", "goblin", "orc"]
    enemy = random.choice(creatures)
    print(f"A {enemy} jumped out from a hidden alcove!")
    enemy_health = random.randint(1, 3)
    while enemy_health > 0:
        attack = random.randint(0, 3)
        if attack == 0:
            print(f"You missed and took damage from the {enemy}.")
            player["health"] -= 1
        else:
            print(f"You hit the {enemy} for {attack} damage.")
            enemy_health -= attack
        if player["health"] <= 0:
            print("You have been defeated.")
            return
    print(f"You defeated the {enemy}!")
    get_loot()

def get_loot():
    loot = random.randint(100, 1000)
    print(f"You found {loot} gold.")
    player["gold"] += loot
    luck = random.randint(0, 3)
    if luck == 3:
        print("You found a potion!")
        player["potions"] += 1

def search():
    luck = random.randint(0, 3)
    if luck == 0:
        print("You were hurt by a trap.")
        player["health"] -= 1
    elif luck == 1:
        print("You found some gold.")
        get_loot()
    elif luck == 2:
        print("You found nothing.")
    else:
        print("You were attacked!")
        start_combat()

def show_player_stats():
    print(f"""
{player["name"]}
=======
HEALTH: {player["health"]}
POTIONS: {player["potions"]}
GOLD: {player["gold"]}
WIN: 1000
""")

def getInput():
    print("Actions")
    print("=======")
    for choice in choices:
        print(choice)
    player_choice = input("What do you want to do? ").lower()
    return player_choice

def print_bar():
    print("========================================================")

questions = [
    {'id': 1, "question": "If you tossed two coins and flipped a regular die, what is probability you get two heads and a 5", "answer": "1/24"},
    {'id': 2, "question": "If you rolled a 12 sided die, what is the probability you get any multiple of 2 and 3", "answer": "2/3"},
    {'id': 3, "question": "If you rolled a 20-sided die, what is the probability you get any multiple of 5, 4, or 3", "answer": "3/5"},
    {'id': 4, "question": "If you rolled a regular die, what is the probability you get an odd number", "answer": "1/2"},
    {'id': 5, "question": "If there are 14 people who play basketball and 36 people who play football, what is the probability of someone playing basketball", "answer": "7/25"},
    {'id': 6, "question": "If you rolled 2 regular die, what is the probability you get a 4 on one and a 3 on the other", "answer": "1/36"},
    {'id': 7, "question": "If you flip two coins, is that independent or dependent", "answer": "independent"},
    {'id': 8, "question": "If you roll one die, and can only flip the other if you roll an odd number, is that dependent or independent", "answer": "dependent"},
    {'id': 9, "question": "If you flip a coin and roll a die, is that independent or dependent", "answer": "independent"},    
    {'id': 10, "question": "If you spin a five sided spinner, and roll a die right after, is that independent of dependent", "answer": "independent"},
    {'id': 11, "question": "If 10 people own cats, 5 own dogs, and 5 own both, how many people own a cat or a dog", "answer": "20"},
    {'id': 12, "question": "If 23 people own cats, 13 own dogs and 14 own both, how many people do not own a cat", "answer": "13"},
    {'id': 13, "question": "If 95 people own cats, 3 people own dogs, and 2 people own both, what fraction of people own dogs", "answer": "1/20"},
    {'id': 14, "question": "If 62 people own snakes, 15 people own gorillas, and 23 people own a hamster, what fraction of people own gorillas", "answer": "3/20"},
    {'id': 15, "question": "If 3 people own a mammal pet, 3 people own reptile pets, and 4 people own no pets, what fraction of people own a pet", "answer": "3/5"} 
]


def math_questions():
    counter = 0
    while questions:
        question = questions[0]
        question_text = question["question"]
        print(question_text)
        user_answer = input("Enter answer: ")        
        correct_answer = question["answer"]
        if user_answer == correct_answer:
            print("Correct!")
            questions.pop(0) 
            return
        else:
            counter += 1
            if counter == 3:
                game_over()
                show_player_stats
                exit()
            else:
                print("Incorrect! Try again!")

# GAME LOGIC========================================
player = {"health": 10, "potions": 3, "attack": 2, "gold": 0}
player["name"] = input("What art thou title? ")
print(f"Welcome to WizardQuest, {player['name']}! For thou comman to be valid, answer a question correctly. Answer the same question wrong 3 times and its game over for you!!!!")

choices = ["move on", "search", "heal", "quit"]
rooms = 0

math_questions()
while True:
    print_bar()
    show_player_stats()
    rooms += 1
    room = create_room()
    print(room)
    
    action = getInput()
    print_bar()
    
    if action == "quit":
        break
        exit()        
    if player["health"] <= 0:
        print("You pass out from injuries.")
        break
    elif action == "move on":
        math_questions()
        print("You move to the next room...")
    elif action == 'search':
        math_questions()
        print("You searched the room...")
        search()
    elif action == 'heal':
        math_questions()
        heal()
    else:
        print("Invalid action.")
    
    input("Press enter to continue")
    print(f"You have been to {rooms} rooms.")
    print(f"You have earned {player['gold']} gold.")
