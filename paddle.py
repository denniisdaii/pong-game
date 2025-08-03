from turtle import Turtle
DIST_MOVED = 20
class Paddle(Turtle):
    def __init__(self, start_pos):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_len=1, stretch_wid=5)
        self.penup()
        self.goto(start_pos)

    def up(self):
        self.goto(self.xcor(), self.ycor()+DIST_MOVED)
        
    def down(self):
        self.goto(self.xcor(), self.ycor() -DIST_MOVED)
        