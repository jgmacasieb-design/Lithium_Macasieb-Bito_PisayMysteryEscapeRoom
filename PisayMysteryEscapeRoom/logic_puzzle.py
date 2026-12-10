from escape_puzzle import EscapePuzzle
class LogicPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Logic Console", "15")
    def display_puzzle(self):
        print("===== LOGIC CONSOLE ===== \n \
                A security code is multiplied by 3,\n\
                then increased by 1\n\
                The result is 57.\n\
              What is the original security code?")
    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out():
            return False
        user_answer = user_answer.strip()
        try:
                self.user_answer = int(self.user_answer)
        except:
                print("Invalid Input: answer must be an integer")
        user_answer = user_answer.strip().upper()
        if self.is_correct(user_answer) == True:
                        self.mark_solved()
                        return True
        else:
                        self.record_attempt()
                        return False