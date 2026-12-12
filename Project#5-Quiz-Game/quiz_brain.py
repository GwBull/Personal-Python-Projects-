class QuizBrain:
    def __init__(self, question_list):
        self.question_number = 0        # which question we're on
        self.score = 0                  # how many right
        self.question_list = question_list

    def still_has_questions(self):
        # True if there are questions left to ask
        return self.question_number < len(self.question_list)
    ## checks if there is still questions to hro through 
    ## return the quesiton number and the length of the question list to see if there are still questions left to ask

    def next_question(self):
        current = self.question_list[self.question_number]
        self.question_number += 1
        user_answer = input(f"Q.{self.question_number}: {current.text} (True/False): ")
        self.check_answer(user_answer, current.answer)
    ## gets the current question from the question list and increments the question number by 1
    ## then it asks the user for their answer and checks if it's correct by calling the check_answer method

    def check_answer(self, user_answer, correct_answer):
        if user_answer.lower() == correct_answer.lower():
            self.score += 1
            print("Correct!")
        else:
            print("Wrong.")
        print(f"The answer was: {correct_answer}")
        print(f"Score: {self.score}/{self.question_number}\n")