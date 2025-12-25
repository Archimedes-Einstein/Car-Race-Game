from turtle import Turtle
STARTING_POSITION = (-220,0)
MOVING_PACE = 10
class Truck:
    def __init__(self):
        self.trunk = Turtle()
        self.trunk.hideturtle()
        self.trunk.penup()
        self.trunk.shape('square')
        self.trunk.color('red')
        self.trunk.shapesize(stretch_len=2)
        self.trunk.goto(STARTING_POSITION)
        self.trunk.showturtle()
        self.speed = MOVING_PACE

    def move_truck_forward(self):
        self.trunk.forward(10)
    def move_truck_backward(self,pace):
        self.trunk.backward(pace)
    def move_left(self):
        position = round(self.trunk.ycor(),5)
        destination = position + self.speed
        x_pos = round(self.trunk.xcor(),5)
        self.trunk.goto(x_pos,y=destination)
    def move_right(self):
        position = round(self.trunk.ycor(),5)
        destination = position - self.speed
        x_pos = round(self.trunk.xcor(),5)
        self.trunk.goto(x_pos,y=destination)
    def reset_position(self,position):
        self.trunk.goto(position[0])
    def reset_color(self,color):
        self.trunk.color(color)
    def accelerate(self):
        self.speed += 0.5