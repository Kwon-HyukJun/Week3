from abc import ABC, abstractmethod
import math

# TODO: Write code for Shape3D with concrete and abstract methods.
class Shape3D(ABC):
    # TODO: Write code for volume method.
    @abstractmethod
    def volume(self):
        pass
    # TODO: Write code for surface_area method.
    @abstractmethod
    def surface_area(self):
        pass
    # TODO: Write code for describe method. You can simply print out the instance\'92s class name and its parameter(s).
    @abstractmethod
    def describe(self):
        pass

# TODO: Write code for subclass Cube.
class Cube(Shape3D):
    # TODO: Complete the initializer method.
    def __init__(self, side):
        self.side = side

    # TODO: Write code for volume method.
    def volume(self):
        return self.side * self.side * self.side
    # TODO: Write code for surface_area method.
    def surface_area(self):
        return 6 * self.side * self.side
    
    def describe(self):
        print(f"side = {self.side}")

# TODO: Implement subclass Sphere
class Sphere(Shape3D):
    # TODO: Complete the initializer method.
    def __init__(self, radius):
        self.radius = radius
        
    # TODO: Write code for volume method.
    def volume(self):
        return 3.14 * self.radius * self.radius * self.radius * 4 / 3
    # TODO: Write code for surface_area method.
    def surface_area(self):
        return 3.14 * self.radius * self.radius * 4
    
    def describe(self):
        print(f"radius = {self.radius}")

# TODO: Implement subclass Cylinder
class Cylinder(Shape3D):
    # TODO: Complete the initializer method.
    def __init__(self, radius, height):
        self.radius, self.height = radius, height
        
    # TODO: Write code for volume method.
    def volume(self):
        return 3.14 * self.radius * self.radius * self.height
    # TODO: Write code for surface_area method.
    def surface_area(self):
        return 3.14 * self.radius * self.radius * 2 + 3.14 * 2 * self.radius * self.height
    
    def describe(self):
        print(f"radius = {self.radius}, height = {self.height}")

# TODO: Instantiate three different objects.
shapes = [
    Cube(2),
    Sphere(3),
    Cylinder(2, 5)
]

for s in shapes:
    s.describe()
    print("Volume:", s.volume())
    print("Surface area:", s.surface_area())
    print("---")

