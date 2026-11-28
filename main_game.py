import class_game

while True:
    print("New turn")
    animatronic_turn = random.choice(animatronics)
    animatronic_turn.move_to()