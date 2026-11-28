import time
import random

class Animatronic():
    def __init__(self, name, initial_room, current_room, ai_level):
        self.name = name
        self.initial_room = initial_room
        self.current_room = initial_room
        self.ai_level = ai_level
    def move_to(self):
            movement = True
            while movement:
                time.sleep(3)
                number = random.randint(1, 20)
                if number <= self.ai_level:
                    new_room = random.choice(self.current_room.bordering)
                    if new_room in self.current_room.bordering:
                        self.current_room = new_room
                        print(f"{self.name} si trova in {new_room.name}")
                        movement = False
                    else:
                        pass
                else:
                    pass
class Room():
    def __init__(self, name):
        self.name = name
        self.bordering = []
    def add_bordering(self, room):
        self.bordering.append(room)
        room.bordering.append(self)

show_stage = Room("Show Stage")
dining_area = Room("Dining Area")
back_room = Room("Back Room")
pirate_cove= Room("Pirate Cove")
restrooms= Room("Restrooms")
kitchen = Room("Kitchen")
supply_closet = Room("Supply Closet")
west_hall = Room("West Hall")
east_hall = Room("East Hall")
office = Room("Office")


pizzerias_rooms = [
    show_stage,
    dining_area,
    pirate_cove,
    restrooms,
    kitchen,
    supply_closet,
    west_hall,
    east_hall,
    office
]

pizzerias_borders= [
    show_stage.add_bordering(dining_area),
    back_room.add_bordering(dining_area),
    restrooms.add_bordering(dining_area),
    pirate_cove.add_bordering(dining_area),
    kitchen.add_bordering(dining_area),
    west_hall.add_bordering(dining_area),
    east_hall.add_bordering(dining_area),
    supply_closet.add_bordering(west_hall),
    office.add_bordering(west_hall),
    office.add_bordering(east_hall)
]

freddy =  Animatronic("Freddy", show_stage, show_stage, 10)
bonnie = Animatronic("Bonnie", show_stage, show_stage, 20)
chica = Animatronic("Chica", show_stage, show_stage, 20)
#foxy = Animatronic("Foxy", pirate_cove, pirate_cove)

print("Game Started!")
print(f"{freddy.name} is on the {freddy.current_room.name}")
print(f"{bonnie.name} is on the {bonnie.current_room.name}")
print(f"{chica.name} is on the {chica.current_room.name}")

animatronics = [
    freddy,
    chica,
    bonnie
]

