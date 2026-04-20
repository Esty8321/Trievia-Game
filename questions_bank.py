from ast import List

from questions import MultipleChoiceQuestion, QuestionBase, TrueFalseQuestion


multiple_choice_questions_data = [

    {
        "text": "What is the capital city of Italy?",
        "options": ["Paris", "Rome", "Berlin", "Madrid"],
        "correct_index": 2
    },
    {
        "text": "Which language is primarily used with FastAPI?",
        "options": ["Java", "Python", "C#", "Go"],
        "correct_index": 2
    },
    {
        "text": "How many days are there in a leap year?",
        "options": ["365", "366", "364", "360"],
        "correct_index": 2
    },
    {
        "text": "Which data structure uses FIFO?",
        "options": ["Stack", "Queue", "Tree", "Graph"],
        "correct_index": 2
    },
    {
        "text": "Which company created the Windows operating system?",
        "options": ["Apple", "Microsoft", "Google", "IBM"],
        "correct_index": 2
    },
    {
        "text": "What is 9 * 8?",
        "options": ["72", "81", "64", "70"],
        "correct_index": 1
    },
    {
        "text": "Which planet is closest to the sun?",
        "options": ["Earth", "Mercury", "Venus", "Mars"],
        "correct_index": 2
    },
    {
        "text": "Which keyword defines a function in Python?",
        "options": ["func", "define", "def", "lambda"],
        "correct_index": 3
    },
    {
        "text": "Which protocol is used for websites?",
        "options": ["FTP", "SMTP", "HTTP", "SSH"],
        "correct_index": 3
    },
    {
        "text": "What is the square root of 81?",
        "options": ["7", "8", "9", "10"],
        "correct_index": 3
    }

]

true_false_questions_data = [

    {
        "text": "Python supports object oriented programming.",
        "correct": True
    },
    {
        "text": "The Earth has two moons.",
        "correct": False
    },
    {
        "text": "HTML is a programming language.",
        "correct": False
    },
    {
        "text": "2 * 6 equals 12.",
        "correct": True
    },
    {
        "text": "A list in Python is immutable.",
        "correct": False
    },
    {
        "text": "The sun rises in the east.",
        "correct": True
    },
    {
        "text": "FastAPI is a Python framework.",
        "correct": True
    },
    {
        "text": "CSS is used to style web pages.",
        "correct": True
    },
    {
        "text": "The boiling point of water is 50 degrees Celsius.",
        "correct": False
    },
    {
        "text": "A triangle has four sides.",
        "correct": False
    }

]


def load_all_questions():
    total_questions: List[QuestionBase] = []
    
    for data in multiple_choice_questions_data:
        total_questions.append( MultipleChoiceQuestion.from_dict(data))
    
    for data in true_false_questions_data:
        total_questions.append( TrueFalseQuestion.from_dict(data))

    return total_questions
