import time
import animals

def play_round():
    animal=animals.random_animal()
    sound=animals.get_sound(animal)

    print("Which animal is this?")
    time.sleep(0.8)
    print(f"\nSound: {sound}!\n")

    guess=input("You answer").strip()
    if guess.lower()==str(animals.get_name(animal)).lower():
        print("It's True!")
        return True
    else:
        print(f"No! The right answer is {animals.get_name(animal)}")


def main():
    print("Hello! Welcome!")
    score=0
    rounds=3
    for i in range(rounds):
        print(f"\nRound {i+1}/{rounds}\n")
        if play_round():
            score+=1
    print(f"The game is ended! Your score: {score}/{rounds}")

if __name__=="__main__":
    main()