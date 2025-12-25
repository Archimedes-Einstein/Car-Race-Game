from symtable import Class
from turtle import Turtle
ALIGNMENT = 'center'
FONT = ('Arial',18,'normal')
END_FONT = ('Arial',22,'bold')
class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        with open('score.txt') as data:
            self.highscore = int(data.read())
        self.score = 0
        self.update_game()

    def update_game(self):
        self.clear()
        self.goto(0, 170)
        self.write(f'High Score:{self.highscore} Score: {self.score}',font=FONT,align=ALIGNMENT)
    def add_point(self):
        self.score += 1
        self.clear()
        self.write(f'High Score:{self.highscore} Score: {self.score}', font=FONT, align=ALIGNMENT)
    def game_over(self):
        self.reset_score(self.score)
        self.penup()
        self.goto(0, 0)
        self.write('Game Over ',font=END_FONT,align=ALIGNMENT)
    def reset_score(self,current_score):
        if current_score > self.highscore:
            self.highscore = 0
            self.highscore += current_score
            with open('score.txt', 'w') as data:
                data.write(f'{self.score}')
        self.score = 0
        self.update_game()

