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
