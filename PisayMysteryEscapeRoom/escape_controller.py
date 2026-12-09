from puzzle_tracker import get_current_puzzle
from puzzle_runner import run_puzzle


def display_escape_success():
    print("====================================")
    print("         ESCAPE SUCCESSFUL!         ")
    print("  You have unlocked the laboratory! ")
    print("====================================")


def solve_current_puzzle():
    current_puzzle = get_current_puzzle()

    if current_puzzle is None:
        display_escape_success()
        return

    if current_puzzle.is_locked_out():
        print(f"SECURITY WARNING: {current_puzzle.puzzle_name} is permanently locked due to 3 incorrect attempts.")
        print("You can no longer proceed with the escape sequence.")
        return

    solved = run_puzzle(current_puzzle)

    if solved:
        next_puzzle = get_current_puzzle()
        if next_puzzle is not None:
            print(f"Next challenge unlocked: {next_puzzle.puzzle_name} is now AVAILABLE.")
        else:
            display_escape_success()
    else:
        print("Returning to the main menu...")
