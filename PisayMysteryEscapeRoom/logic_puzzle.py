class CipherPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Logic Console", "15")
    def display_puzzle(self):
        print("===== LOGIC CONSOLE ===== \
                A security code is multiplied by 3,\
                then increased by 1\
                The result is 57.\
              What is the original security code?")
    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out() == True:
            self.user_answer = (self.user_answer).strip()
            try:
                self.user_answer = int(self.user_answer)
            except:
                print("Invalid Input: answer must be an integer")
            if self.is_correct() == True:
                self.mark_solved()
                return True
            else:
                self.record_attempt
                return False
        else:
            return False#