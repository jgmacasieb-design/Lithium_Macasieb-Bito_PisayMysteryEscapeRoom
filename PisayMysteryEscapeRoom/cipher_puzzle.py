class CipherPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Cipher Terminal", "PISAY")
    def display_puzzle(self):
        print("===== CIPHER TERMINAL ===== \
                Decode the encrypted message:\
                QJTBZ \
                Hint: Move each letter one position \
                backward in the alphabet.")
    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out() == True:
            self.user_answer = (self.user_answer).strip()
            self.user_answer = (self.user_answer).upper()
            if self.is_correct() == True:
                self.mark_solved()
                return True
            else:
                self.record_attempt
                return False
        else:
            return False#