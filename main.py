from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

screen = Screen()
screen.bgcolor("black")
screen.title("PONG GAME!!!")
screen.setup(800, 600)
screen.tracer(0)
screen.listen()

r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))
ball = Ball()
score = Scoreboard()

screen.onkeypress(fun = r_paddle.go_up, key = "Up")
screen.onkeypress(fun = r_paddle.go_down, key = "Down")
screen.onkeypress(fun = l_paddle.go_up, key = "w")
screen.onkeypress(fun = l_paddle.go_down, key = "s")

game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    #detects collision with upper and lower wall
    if ball.ycor() > 285 or ball.ycor() < -285:
        ball.bounce_y()

    #detects collision with paddle
    if ball.xcor() > 330 and ball.distance(r_paddle) < 45 or ball.xcor() < -330 and ball.distance(l_paddle) < 45:
        ball.bounce_x()

    #detects r paddle misses
    if ball.xcor() > 380:
        ball.reset_pos()
        score.p1_point()

    #detects l paddle misses
    if ball.xcor() < -380:
        ball.reset_pos()
        score.p2_point()


screen.exitonclick()