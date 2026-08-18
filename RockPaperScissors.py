import random

class Round:
    def __init__(self, player_move, computer_move):
        self.player_move = player_move
        self.computer_move = computer_move
        self.result = self.get_res(player_move, computer_move)

    def get_res(self, player, computer):
        if player == computer:
            return "Tie"

        if ((player == "rock" and computer == "scissors") or \
           (player == "paper" and computer == "rock") or \
           (player == "scissors" and computer == "paper")):
            return "Player wins"

        return "Computer wins"

def main():
    moves = ["rock", "paper", "scissors"]
    stack = [] # To store rounds for undo functionality
    playerwins, computerwins = 0, 0

    print("Welcome to Rock-Paper-Scissors!")
    print("Enter 'rock', 'paper', 'scissors' to play.")
    print("Enter 'undo' to revert the last round.")
    print("Enter 'quit' to exit the game.")

    while True:
        choice = input(f"\nEnter move (rock/paper/scissors), 'undo' to revert, 'quit' to exit (Player: {playerwins}, Computer: {computerwins}): ").lower().strip()

        if choice == 'quit':
            break

        if choice == 'undo':
            if stack:
                last_round = stack.pop()
                if last_round.result == "Player wins":
                    playerwins -= 1
                elif last_round.result == "Computer wins":
                    computerwins -= 1
                print(f"Last round undone. Current score: Player {playerwins}, Computer {computerwins}")
            else:
                print("No rounds to undo.")
            continue

        if choice not in moves:
            print("Invalid move. Please choose 'rock', 'paper', or 'scissors'.")
            continue

        computer_choice = random.choice(moves)
        print(f"Player chose: {choice}")
        print(f"Computer chose: {computer_choice}")

        current_round = Round(choice, computer_choice)
        stack.append(current_round)

        print(f"Result: {current_round.result}")

        if current_round.result == "Player wins":
            playerwins += 1
        elif current_round.result == "Computer wins":
            computerwins += 1

    print("\n--- Game Over ---")
    print(f"Final Score: Player {playerwins}, Computer {computerwins}")
    if playerwins > computerwins:
        print("Player wins the game!")
    elif computerwins > playerwins:
        print("Computer wins the game!")
    else:
        print("It's a tie game!")

if __name__ == '__main__':
    main()