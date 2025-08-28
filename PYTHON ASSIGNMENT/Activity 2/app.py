# Parent Class
class Vehicle:
    def move(self):
        # Placeholder method (will be overridden by children)
        pass


# Child Class 1
class Car(Vehicle):
    def move(self):
        return "🚗 The car is driving on the road!"


# Child Class 2
class Plane(Vehicle):
    def move(self):
        return "✈️ The plane is flying in the sky!"


# Child Class 3
class Boat(Vehicle):
    def move(self):
        return "🚤 The boat is sailing on the water!"


# Child Class 4
class Bicycle(Vehicle):
    def move(self):
        return "🚴 The bicycle is being pedaled on the street!"


# Demonstration of polymorphism
vehicles = [Car(), Plane(), Boat(), Bicycle()]

for v in vehicles:
    print(v.move())