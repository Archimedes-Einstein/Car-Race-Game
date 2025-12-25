import random
import time
from turtle import Turtle,Screen
from wheels import Wheels
from truck import Truck
from  car_manager import CarManager
from cars import Cars
from score import ScoreBoard
screen = Screen()
screen.tracer(0)
screen.setup(width=500, height=400)
screen.bgcolor('blue')
screen.title('My Car Race game')
scoreboard = ScoreBoard()
car = Cars()
other_cars = CarManager()
screen.tracer(1)

def move_forward():
    screen.tracer(0)
    car.move_car_forward()
    screen.tracer(1)
def move_backward():
    screen.tracer(0)
    car.move_car_backward()
    screen.tracer(1)
def move_left():
    screen.tracer(0)
    car.move_car_left()
    screen.tracer(1)
def move_right():
    screen.tracer(0)
    car.move_car_right()
    screen.tracer(1)



game_on = True
game_speed = 0.1
while game_on:
    screen.listen()
    chance = random.randint(0,20)
    time.sleep(game_speed)
    screen.tracer(0)
    if chance == 5:
        other_cars.create_cars()
    other_cars.move_forward(10)
    # Detection of Collision with other Cars
    for vehicle in other_cars.cars:
        if car.detect_collision(vehicle.car_trunk.trunk):
            scoreboard.game_over()
            game_on =False
    # Detection of Collision with wall
    if car.car_trunk.trunk.xcor() > 220 or car.car_trunk.trunk.ycor() >170 or car.car_trunk.trunk.xcor() < -220 or car.car_trunk.trunk.ycor() < -170:
        scoreboard.game_over()
        game_on = False
    # Pass Detector
    for motor in other_cars.cars:
        distance_apart = car.car_trunk.trunk.xcor() - motor.car_trunk.trunk.xcor()
        if distance_apart == 40:
            game_speed *= 0.9
            car.accelerate_car()
            scoreboard.add_point()
    screen.onkey(move_left, 'Up')
    screen.onkey(move_right, 'Down')
    screen.onkey(move_backward, 'Left')
    screen.onkey(move_forward, 'Right')
    screen.tracer(1)

screen.mainloop()