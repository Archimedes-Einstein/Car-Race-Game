import random

from cars import Cars
RANDOM_POSITIONS = [
    [[(233,15),(267,15),(233,-15),(267,-15)],[(250,0)],[(230,6),(269,6),(230,-6),(269,-6)]],
    [[(233,115),(267,115),(233,85),(267,85)],[(250,100)],[(230,106),(269,106),(230,94),(269,94)]],
    [[(233,-85),(267,-85),(233,-115),(267,-115)],[(250,-100)],[(230,-94),(269,-94),(230,-106),(269,-106)]],
    [[(233,185),(267,185),(233,155),(267,155)],[(250,170)],[(230,176),(269,176),(230,164),(269,164)]],
    [[(233,-155),(267,-155),(233,-185),(267,-185)],[(250,-170)],[(230,-164),(269,-164),(230,-176),(269,-176)]],
]

COLOR = ['green','pink','yellow','orange','violet','purple']

class CarManager:
    def __init__(self):
        self.cars = []
        self.create_cars()

    def create_cars(self):
        other_cars = Cars()
        other_cars.reset_position(random.choice(RANDOM_POSITIONS))
        other_cars.reset_color(random.choice(COLOR))
        self.cars.append(other_cars)

    def move_forward(self,pace):
        for car in self.cars:
            car.move_car_backward(pace)