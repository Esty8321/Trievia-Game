
from game import Game
from questions_bank import load_all_questions


def main():
    questions_sources = load_all_questions()
    game = Game(questions_sources, 10)
    game.run()
    
    
    
if __name__ == "__main__":
    main()
    
   
    