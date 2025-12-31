from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.hideturtle()
        self.penup()
        self.p1_score = 0
        self.p2_score = 0
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.goto(x=-100, y=270)
        self.write(arg=f"p1: {self.p1_score}", align="center", font=("Courier", 16, "normal"))
        self.goto(x=100, y=270)
        self.write(arg=f"p2: {self.p2_score}", align="center", font=("Courier", 16, "normal"))

    def p1_point(self):
        self.p1_score += 1
        self.update_scoreboard()

    def p2_point(self):
        self.p2_score += 1
        self.update_scoreboard()