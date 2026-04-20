import random
from typing import List
from questions import QuestionBase
from timer import Timer

INSTRUCTIONS_FILE_PATH = "C:\\Esty\\Triviea-Game\\game_instructions.txt"


class Game:
    
    def __init__(self, question_sources: List[QuestionBase], num_questions: int = 10):
        if num_questions > len(question_sources):
            raise ValueError("Not enough questions to start the game.")
        
        self.question_sources = question_sources
        self.num_questions = num_questions
        self.score = 0
        
        # self.selected_questions = []
        
        
    @staticmethod
    def display_instructions():
        with open(INSTRUCTIONS_FILE_PATH, "r", encoding="utf-8") as file:
             instructions = file.read()
        print(instructions)
        
    
    def _select_questions(self):
        return random.sample(self.question_sources, self.num_questions)
    
    
    @staticmethod
    def _display_question(question: QuestionBase):
        print("\n" + question.get_question_text())
        options = question.get_options()
        for idx, option in enumerate(options, 1):
                print(f"{idx}. {option}")
                
    @staticmethod
    def get_user_input(question):
        while True:
            try:
                choice = int(input("Choose option: "))
                if 1 <= choice <= len(question.get_options()):
                    return choice
                else:
                    print(f"Please enter a number between 1 and {len(question.get_options())}.")
            except ValueError:
                print("Invalid input. Please enter a number.")
    
    
    def _check_answer(self, question: QuestionBase, choice: int):
        if question.validate_answer(choice):
            print("Correct!")
            self.score +=  (100 / self.num_questions)
            return True
        else:
            print("Wrong!")
            return False
        
      
    @staticmethod
    def _calculate_grade(precent: int):
        if precent >= 90 and precent <= 100:
            return 'A'
        if precent >= 80 and precent <= 89:
            return 'B'
        if precent >= 70 and precent <=79:
            return 'C'
        if precent >= 60 and precent <=69:
            return 'D'
        if precent >= 0 and precent <=59:
            return 'E'
        return 'UnKnown'
    

    def _display_final_score(self):
        grade = self._calculate_grade(self.score)
        print("\n===== Game Over =====")
        print(f"Final Score: {self.score}")
        print(f"Letter Grade: {grade}")
        return self.score, grade
    
    
    def run(self):
        self.display_instructions()
        
        print("Let's start to play--")
        
        select_questions = self._select_questions()
        
        # 4
        for question in select_questions:
            
            self._display_question(question)
            
            with Timer():
                choice = self.get_user_input(question)
            
            self._check_answer(question, choice)
            
            
        score, grade = self._display_final_score()
        return score, grade
            
            
        

    
    
    
                
                
    
    
    
    
    
    
        
    
    
        
        