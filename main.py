from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time
left_start = (-350, 0)
right_start = (350, 0)
screen = Screen()
rpaddle = Paddle(right_start)
lpaddle = Paddle(left_start)
ball = Ball()
scoreboard = Scoreboard()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong")
screen.tracer(0)



    
screen.listen()
screen.onkeypress(rpaddle.up, "Up")
screen.onkeypress(rpaddle.down, "Down")

screen.onkeypress(lpaddle.up, "w")
screen.onkeypress(lpaddle.down, "s")

playing = True

while playing:
    screen.update()
    time.sleep(ball.move_speed)
    ball.move()
    
    # Detect collision with walls
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()
        
    # Detect collision with paddle
    if ball.distance(rpaddle) < 50 and ball.xcor() > 320 or ball.distance(lpaddle) < 50 and ball.xcor() < -320:
        ball.bounce_x()
        ball.increase_speed()
    
    
    # Detect R Paddle misses
    if ball.xcor() > 380:
        ball.reset_pos()
        scoreboard.l_point()
    # Detect L Paddle misses
    if ball.xcor() < -380:
        ball.reset_pos()
        scoreboard.r_point()
    




screen.exitonclick()

