from turtle import Turtle
class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.x_move = 10
        self.y_move = 10
        self.move_speed = 0.1
    
    def move(self):
        self.goto(self.xcor()+self.x_move, self.ycor()+self.y_move)
        
    def bounce_y(self):
        self.y_move *= -1
    
    def bounce_x(self):
        self.x_move *= -1 
        self.move_speed *= 0.9
    
    def reset_pos(self):
        self.goto(0,0)
        self.move_speed = 0.1
        self.bounce_x()
        
    def increase_speed(self):
        if self.x_move > 0:
            self.x_move +=2
        elif self.x_move < 0:
            self.x_move -=2
        elif self.y_move > 0:
            self.y_move += 2
        else:
            self.y_move -=2
            
