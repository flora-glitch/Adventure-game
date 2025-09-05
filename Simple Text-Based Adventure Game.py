# Simple Text-Based Adventure Game

def start_game():
    """Main game function."""
    print("Welcome to the Text Adventure Game!")
    print("You are in a dark forest. You see two paths: left and right.")
    choice = input("Which path do you choose? (left/right): ").lower()

    if choice == "left":
        left_path()
    elif choice == "right":
        right_path()
    else:
        print("Invalid choice. Try again.")
        start_game()

def left_path():
    """Left path scenario."""
    print("You chose the left path. You find a treasure chest!")
    print("But it's guarded by a dragon. What do you do?")
    choice = input("Fight or run? (fight/run): ").lower()

    if choice == "fight":
        print("You bravely fight the dragon and win! You take the treasure. You win!")
    elif choice == "run":
        print("You run away safely. The adventure ends.")
    else:
        print("Invalid choice. You hesitate and the dragon attacks. Game over.")

def right_path():
    """Right path scenario."""
    print("You chose the right path. You encounter a river.")
    print("You can swim across or look for a bridge.")
    choice = input("Swim or look? (swim/look): ").lower()

    if choice == "swim":
        print("You swim across but get tired. You make it to the other side. You find a village and win!")
    elif choice == "look":
        print("You find a hidden bridge and cross safely. You discover a hidden cave with gold. You win!")
    else:
        print("Invalid choice. You fall into the river. Game over.")

if __name__ == "__main__":
    start_game()