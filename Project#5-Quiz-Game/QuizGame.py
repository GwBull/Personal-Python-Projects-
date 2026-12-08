
from question_model  import question

from data import question_data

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
    new_question = question(question_text, question_answer)
    ## this creats a new question by saying this question is eqault to a question data tytpe with the question text and correct answer as parameters
    question_bank.append(new_question)
    ## this adds the new question object to the question_bank list so that we can use it in the quiz game

  
def print_question_bank():
    for question in question_bank:
        print(question.text)
        print(question.answer)
    ## this prints the question text and correct answer for each question object in the question_bank list so that we can see what questions we have created
    ## item is 

print_question_bank()