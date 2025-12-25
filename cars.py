from truck import Truck
from wheels import Wheels
from head_lights import HeadLights
class Cars:
    def __init__(self):
        self.car_wheels = Wheels()
        self.car_trunk = Truck()
        self.head_lights = HeadLights()

    def move_car_forward(self):
        self.car_wheels.move_wheels_forward()
        self.car_trunk.move_truck_forward()
        self.head_lights.move_head_lights_forward()
    def move_car_backward(self,pace=10):
        self.car_wheels.move_wheels_backward(pace)
        self.car_trunk.move_truck_backward(pace)
        self.head_lights.move_head_lights_backward(pace)
    def move_car_left(self):
        self.car_wheels.move_wheels_left()
        self.car_trunk.move_left()
        self.head_lights.move_head_lights_left()
    def move_car_right(self):
        self.car_wheels.move_wheels_right()
        self.car_trunk.move_right()
        self.head_lights.move_head_lights_right()
    def reset_position(self,position):
        self.car_wheels.reset_position(position[0])
        self.car_trunk.reset_position(position[1])
        self.head_lights.reset_position(position[2])
    def reset_color(self,color):
        self.car_trunk.reset_color(color)
    def detect_collision(self,cars):
        return self.car_trunk.trunk.distance(cars) < 40
    def accelerate_car(self):
        self.car_trunk.accelerate()
        self.car_wheels.accelerate()
        self.head_lights.accelerate()