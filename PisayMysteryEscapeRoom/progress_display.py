Python
from puzzle_setup import escape_puzzles


def view_progress():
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
