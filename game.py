import sys
import time as t

name = input("Welcome! Young knight. What should we call you? ")

print(f"You have been chosen to rescue the princess, {name}. can you do it? (y/n)")
answer = input().lower()

def battle():
    health1 = 100
    health2 = 100
    print("Defeat the monster before you get defeated.")
    t.sleep(2)
    while True:
        hit = input("press X and enter to hit it!")
        t.sleep(3)
        if hit.lower() == "x":
            health2 -= 10
            t.sleep(0.5)
        if health2 == 0:
            print("congrats! you defeated the monster!")
            t.sleep(2)
            break
        health1 =-10
        print("")
        print("The monster hits you!")
        t.sleep(1)
        print("")
        if health1 == 0:
            print("")
            print("You lost! Try again")
            sys.exit()
    return 1


def main():
    print("loading...")
    t.sleep(3)
    print("You have arrived. there are three doors in front of u. which door do u want to open?")
    door = int(input("(1-3) "))
    if door == 1:
        print("Baah! You died from toxic gas!")
        sys.exit()
    elif door == 3:
        print("huh?")
        sys.exit()
    elif door == 2:
        print("Theres a giant monster in front of you. Pick up the sword next to you to fight it")
        t.sleep(2)
    battle()
    print("")
    print("Theres a hallway leading to a big door.")
    walk_input = input("press w to walk towards it... ")
    def walk():
        print("")
        print("gasp. The princess is there.")
        print("")
        t.sleep(1)
        print("YOU WON!")
    if walk_input.lower() == "w":
        walk()
    else:
        print("Please walk towards the door...")
        t.sleep(2)
        walk()

    


if answer == "y":
    main()
elif answer == "n":
    sys.exit()
else:
    print("invalid input")