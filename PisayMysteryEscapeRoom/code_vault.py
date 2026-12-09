from escape_puzzle import EscapePuzzle


class CodeVault(EscapePuzzle):
    def __init__(self):
        super().__init__("Final Security Lock", "5152")

    def display_puzzle(self):
        print("===== FINAL SECURITY LOCK =====")
        print("Combine the following clues:")
        print("1. Number of letters in the decoded")
        print("   message from Puzzle 1.")
        print("2. Original security code from Puzzle 2.")
        print("3. Number of puzzles before this vault.")
        print("Enter the final four-digit code.")

    def check_answer(self, user_answer):
        # Prevent checking if already solved or locked out
        if self.get_status() or self.is_locked_out():
            return False

        cleaned_answer = str(user_answer).strip()

        # Verify length is 4 and all characters are digits
        if len(cleaned_answer) == 4 and cleaned_answer.isdigit():
            if self.is_correct(cleaned_answer):
                self.mark_solved()
                return True

        self.record_attempt()
        return False #