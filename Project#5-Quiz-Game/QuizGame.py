
from question_model  import question

from data import question_data

from quiz_brain import QuizBrain

## this gets the question data from the question_model file and creates a list of question objects

logo = r"""
   ___________
  |  _______  |
  | |   ?   | |
  | |  ???  | |
  | |_______| |
  |___________|
   QUIZ  GAME
  True or False?
"""
print(logo)

question_bank = []
## this creates an empty list called question_bank that we can use to store the question objects that we create from the question_data list

for questions in question_data:
    ## this gets the question text and answer from the question_data list and creates a new question object
    ## this loop goes through the whole dictionary in the question_data list and creates a new question object for each question
    question_text = questions["text"]
    ## this gets the question from the question_data list and creates a new question object that we can use in the quiz game
    ## from the other file question_model.py
    ## the dictionary in that file is called question data and it contains the question text and the correct answer
    question_answer = questions["answer"]
    ## this creates a new question object using the question text and correct answer
    ## it knows the naser becasue in the question_model.py file we created a class called question that takes in the question text and correct answer as parameters
    ## for example "What is the capital of France?" and "Paris" are the question text and correct answer respectively
    ## they are divided by a semicolon and the question object is created using the question class in the question_model.py file
    ## it knows the difference between the question text and correct answer because in the question_model.py file we created a class called question that takes in the question text and correct answer as parameters
    new_question = question(question_text, question_answer)
    ## this creats a new question by saying this question is eqault to a question data tytpe with the question text and correct answer as parameters
    question_bank.append(new_question)
    ## this adds the new question object to the question_bank list so that we can use it in the quiz game

quiz = QuizBrain(question_bank)
## this creates a new quiz object using the QuizBrain class in the quiz_brain.py file and passes in the question_bank list as a parameter so that we can use it in the quiz game
## creattes quiz brain object which uses a question bank list as a parameter so that we can use it in the quiz game

while quiz.still_has_questions():
    quiz.next_question()
## simple while loop that checks if there are still questions left to ask and if so, it calls the next_question method in the QuizBrain class to ask the next question

print(f"Quiz over! Final score: {quiz.score}/{quiz.question_number}")

  
def print_question_bank():
    for question in question_bank:

        print(question.text)
    ## this prints the question text and correct answer for each question object in the question_bank list so that we can see what questions we have created

print_question_bank()