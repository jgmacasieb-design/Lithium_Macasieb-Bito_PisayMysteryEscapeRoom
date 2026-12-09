from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault
from escape_puzzle import EscapePuzzle

cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

escape_puzzles = [cipher_terminal, logic_console, final_vault]

# Step 9 – Create the Polymorphic Puzzle Function
def run_puzzle(puzzle):
    puzzle.display_puzzle()
    user_answer = input("Enter your answer: ")
    is_valid = puzzle.check_answer(user_answer)

    if is_valid:
        print(f"Access Granted! {puzzle.puzzle_name} solved.")
    else:
        attempts = puzzle.get_attempts()
        remaining = 3 - attempts
        print(f"Access Denied! Incorrect answer.")
        print(f"Incorrect attempts: {attempts}/3 | Remaining attempts: {remaining}")
        if puzzle.is_locked_out():
            print(f"SECURITY WARNING: {puzzle.puzzle_name} is now permanently SECURITY LOCKED!")

    return is_valid


# Step 10 – Identify the Current Puzzle
def get_current_puzzle():
    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle
    return None


# Step 11 – Display Puzzle Progress
def view_progress():
    print("")
    print("===== PUZZLE PROGRESS =====")
    found_first_unsolved = False

    for index, puzzle in enumerate(escape_puzzles, start=1):
        if puzzle.get_status():
            status = "SOLVED"
        elif not found_first_unsolved:
            found_first_unsolved = True
            if puzzle.is_locked_out():
                status = "SECURITY LOCKED"
            else:
                status = "AVAILABLE"
        else:
            status = "LOCKED"

        print(f"{index}. {puzzle.puzzle_name} - {status}")
        print("")
# Step 12 – Display Incorrect Attempt Records
def view_attempts():
    print("===== INCORRECT ATTEMPTS =====")
    total_attempts = 0

    for puzzle in escape_puzzles:
        attempts = puzzle.get_attempts()
        total_attempts += attempts
        print(f"{puzzle.puzzle_name}: {attempts}")

    print("----------------------------")
    print(f"Total Incorrect Attempts: {total_attempts}")


# Step 13 – Implement the Puzzle-Solving Process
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


