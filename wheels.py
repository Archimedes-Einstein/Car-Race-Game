from turtle import Turtle
STARTING_POSITIONS = [(-203,15),(-237,15),(-203,-15),(-237,-15)]
RESET_POSITIONS = [(233,15),(267,15),(233,-15),(267,-15)]
MOVING_PACE = 10
class Wheels:
    def __init__(self):
        self.wheels = []
        self.create_wheels()
        self.speed = MOVING_PACE
        self.first_wheel = self.wheels[0]
        self.second_wheel = self.wheels[1]
        self.third_wheel = self.wheels[2]
        self.fourth_wheel = self.wheels[3]

    def create_wheels(self):
        for position in STARTING_POSITIONS:
            self.add_wheel(position)

    def add_wheel(self,position):
        wheel = Turtle()
        wheel.penup()
        wheel.hideturtle()
        wheel.shape('square')
        wheel.color('black')
        wheel.shapesize(stretch_len=0.4,stretch_wid=0.4)
        wheel.goto(position)
        wheel.showturtle()
        self.wheels.append(wheel)
    def move_wheels_forward(self):
        for wheel in self.wheels:
            wheel.forward(10)

    def move_wheels_backward(self,pace):
        for wheel in self.wheels:
            wheel.backward(pace)
    def move_wheels_left(self):
        for wheel in self.wheels:
            x_pos = round(wheel.xcor(),5)
            y_pos = round(wheel.ycor(),5)
            destination = y_pos + self.speed
            wheel.goto(x_pos,destination)
    def move_wheels_right(self):
        for wheel in self.wheels:
            x_pos = round(wheel.xcor(),5)
            y_pos = round(wheel.ycor(),5)
            destination = y_pos - self.speed
            wheel.goto(x_pos,destination)
    def reset_position(self,position):
        for wheel_index in range(0,len(self.wheels)):
            self.wheels[wheel_index].goto(position[wheel_index])
    def accelerate(self):
        self.speed += 0.5