import player

class TextAdventureGame:
    def __init__(self):
        raw_name = input("What is your name? ").strip().title()
        self.player = player.Player(raw_name)

    def start(self):
        print(f"\n{self.player.name} wakes up in a dark room.")
        print("In the room, there is a closet, a window, a door, and a nightstand.\n")

        if self._play_first_room():
            self._play_hallway()

    def _play_first_room(self) -> bool:
        while True:
            action = input(f"Where does {self.player.name} go? (closet/window/door/nightstand): ").lower().strip()

            if action == "closet":
                print("Inside the closet, there is a spooky skeleton! Game Over.")
                return False

            elif action == "window":
                print("The window is boarded up tight with wooden planks.")

            elif action == "door":
                if self.player.has_key_starting_room:
                    print("\nYou unlock the door with the key!")
                    print(f"{self.player.name} escaped the room!")
                    return True
                else:
                    print("The door is locked. You need a key.")

            elif action == "nightstand":
                if not self._handle_nightstand():
                    return False

            else:
                print("Invalid action. Try looking at the closet, window, door, or nightstand.")

    def _handle_nightstand(self) -> bool:
        print("The nightstand has two drawers: top and bottom.")
        drawer = input(f"Which drawer does {self.player.name} open? (top/bottom): ").lower().strip()

        if drawer == "top":
            print("A spider bites you! You lost.")
            return False
        elif drawer == "bottom":
            if not self.player.has_key_starting_room:
                print("Inside the bottom drawer, you find a key!")
                self.player.has_key_starting_room = True
            else:
                print("The bottom drawer is empty.")
        else:
            print("Invalid choice. You step away from the nightstand.")
        return True

    def _play_hallway(self):
        print(f"\n{self.player.name} steps out into a quiet hallway...")
        while True:
            print("There are two doors ahead: one on the left, and one on the right.")
            door = input(f"Which door does {self.player.name} open? (left/right): ").lower().strip()

            if door == "left":
                self._left_room()
            elif door == "right":
                print("You open the door on the right...")
                break
            else:
                print("Invalid direction. Please pick left or right.")

    def _left_room(self):
        print("The door opens slowly... \n")
        print("It leads into an old study. An partialy barricated window sits behind the desk...")
        print("Shimmering moonlight permeates the barricaded large window, partially illuminating the room...")
        print("A large bookshelf takes up the right wall, the left wall bein dotted by a myraid of framed pictures...")
        
        left_room_choice = input(f"Where does {self.player.name} check? (right wall/left wall/desk)").lower().strip()

        if left_room_choice == "desk":
            print("\n You walk behind the desk...")
            print("Papers, documents and scripts lay disorganized on the desk. The desk has two drawers. A trashcan sits under the desk... ")
            desk_choice = input(f"Where does {self.player.name} check? (right drawer/left drawer/trashcan)")

            if desk_choice == "right drawer":
                print("You open the drawer...")
                print("Inside the drawer, amongst other documents, a torn paper stands out...")
                print(f"You pick up pice of paper. On it is a list of book titles. One is circled with red... \n")
                print("Maybe the book can be found amongst the many books contained by the bookshelf? \n")
                self.player.has_clue_right_room_hallway_desk_right = True

            if desk_choice == "left drawer":
                print("\n You open the drawer...")
                print("Inside the drawer, amongst other things, you spot a torn pice of paper...")
                print(f"You pick up the pice of paper. On it is a list of numbers. Two numbers are circled with red... \n")
                print("You can't figure out what the numbers mean, not when this only one pice of a larger paper...")
                self.player.has_clue_right_room_hallway_desk_left = True

            if self.player.has_clue_right_room_hallway_desk_left and self.player.has_clue_right_room_hallway_desk_right:
                print("You piece the torn papers together...")
                print("Maybe the book can be found somewhere on the vast bookshelf?")
                

        if left_room_choice == "right wall":
            print("You walk up to the bookshelf, the broad, extensive bookshelf streches beyond your peripheral vision...")
            print("Books and tomes of all kinds rest snugly on the shelves, you can't possibly flip through all of them...")



if __name__ == "__main__":
    game = TextAdventureGame()
    game.start()            