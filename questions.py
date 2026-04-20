
from abc import ABC, abstractmethod
from typing import Any, Dict


class QuestionBase(ABC):    
    @abstractmethod
    def get_question_text(self):
        pass
    
     
    @abstractmethod
    def get_options(self):
        pass
    
    
    @abstractmethod
    def validate_answer(self, choice):
        pass
       
    
class MultipleChoiceQuestion(QuestionBase):
    
    def __init__(self, text: str, options: list, correct_index: int):
        self._text = text
        self._options = options
        self.__correct_index = correct_index
    
    def get_question_text(self):
        return self._text
    
    
    def get_options(self):
        return self._options
    
    
    def validate_answer(self, choice):
        if type(choice) != int:
            raise ValueError("Choice must be an integer index.")
        return choice == self.__correct_index
    
    
    @property
    def correct_index(self):
        return self.__correct_index
    
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        return cls(
            text=data['text'],
            options=data['options'],
            correct_index=data['correct_index']
        )
        
        
class TrueFalseQuestion(QuestionBase):
    def __init__(self, text: str, correct: bool):
        self._text = text
        self.__correct = correct
    
    
    @property
    def correct_index(self):
        return 2 if self.__correct else 1
    
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        return cls(
            text=data['text'],
            correct=data['correct']
        )
        
    def get_question_text(self):
        return self._text
    
    
    def get_options(self):
        return ["False", "True"]


    def validate_answer(self, choice):
        if type(choice) != int:
            raise ValueError("Choice must be an integer index.")
        return choice == self.correct_index