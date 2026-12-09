from puzzle_setup import escape_puzzles


def view_attempts():
    print("===== INCORRECT ATTEMPTS =====")
    total_attempts = 0

    for puzzle in escape_puzzles:
        attempts = puzzle.get_attempts()
        total_attempts += attempts
        print(f"{puzzle.puzzle_name}: {attempts}")

    print("----------------------------")
    print(f"Total Incorrect Attempts: {total_attempts}")
