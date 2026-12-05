class Player:
    def __init__(self, name: str):
        self.name = name if name else "name"
        self.has_key_starting_room = False
        self.has_clue_right_room_hallway_desk_right = False
        self.has_clue_right_room_hallway_desk_left = False
