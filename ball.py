from turtle import Turtle

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.new_x = self.xcor()
        self.new_y = self.ycor()
        self.ball_speed_x = 10
        self.ball_speed_y = 10
        self.move_speed = 0.1

    def bounce_y(self):
        self.ball_speed_y *= -1

    def bounce_x(self):
        self.ball_speed_x *= -1
        self.move_speed *= 0.9

    def move(self):
        self.new_x += self.ball_speed_x
        self.new_y += self.ball_speed_y
        self.goto(self.new_x, self.new_y)

    def reset_pos(self):
        self.new_x = 0
        self.new_y = 0
        self.move_speed = 0.1
        self.bounce_x()




