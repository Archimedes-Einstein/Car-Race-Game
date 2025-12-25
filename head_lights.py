from turtle import Turtle
STARTING_POSITIONS = [(-200,6),(-239,6),(-200,-6),(-239,-6)]
RESET_POSITIONS = [(230,6),(269,6),(230,-6),(269,-6)]
MOVING_PACE = 10
class HeadLights:
    def __init__(self):
        self.head_lights = []
        self.create_head_lights()
        self.speed = MOVING_PACE
        self.first_wheel = self.head_lights[0]
        self.second_wheel = self.head_lights[1]
        self.third_wheel = self.head_lights[2]
        self.fourth_wheel = self.head_lights[3]

    def create_head_lights(self):
        for position in STARTING_POSITIONS:
            self.add_head_light(position)

    def add_head_light(self,position):
        head_light = Turtle()
        head_light.penup()
        head_light.hideturtle()
        head_light.shape('square')
        head_light.color('white')
        head_light.shapesize(stretch_len=0.1,stretch_wid=0.1)
        head_light.goto(position)
        head_light.showturtle()
        self.head_lights.append(head_light)
    def move_head_lights_forward(self):
        for head_light in self.head_lights:
            head_light.forward(10)

    def move_head_lights_backward(self,pace):
        for head_light in self.head_lights:
            head_light.backward(pace)
    def move_head_lights_left(self):
        for head_light in self.head_lights:
            x_pos = round(head_light.xcor(),5)
            y_pos = round(head_light.ycor(),5)
            destination = y_pos + self.speed
            head_light.goto(x_pos,destination)
    def move_head_lights_right(self):
        for head_light in self.head_lights:
            x_pos = round(head_light.xcor(),5)
            y_pos = round(head_light.ycor(),5)
            destination = y_pos - self.speed
            head_light.goto(x_pos,destination)
    def reset_position(self,position):
        for i in range(0,4):
            self.head_lights[i].goto(position[i])
    def accelerate(self):
        self.speed += 0.5