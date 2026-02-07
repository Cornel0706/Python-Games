from turtle import Turtle

FONT = ("Courier", 24, "normal")
ALIGNMENT = "center"


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.color("black")
        self.penup()
        self.hideturtle()
        self.level = 1
        self.update_score()


    def update_score(self):
        self.clear()
        self.goto(150, 260)
        self.write(f"Level: {self.level}", align = ALIGNMENT, font=FONT)

    def point(self):
        self.level += 1
        self.update_score()

    def game_over(self):
        self.goto(0,0)
        self.write("GAME OVER!", align = ALIGNMENT, font=FONT)