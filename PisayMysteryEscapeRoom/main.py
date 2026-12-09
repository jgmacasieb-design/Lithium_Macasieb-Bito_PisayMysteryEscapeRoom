#STEP 14
import game_system


def main():
    while True:
        print("====================================")
        print("     PISAY MYSTERY ESCAPE ROOM      ")
        print("====================================")
        print("1. View Puzzle Progress")
        print("2. Solve Current Puzzle")
        print("3. View Incorrect Attempts")
        print("4. Exit Game")
        print("====================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            game_system.view_progress()
        elif choice == "2":
            game_system.solve_current_puzzle()
        elif choice == "3":
            game_system.view_attempts()
        elif choice == "4":
            print("Exiting Pisay Mystery Escape Room. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()