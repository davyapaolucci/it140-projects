"""Project Two starter for the student's text-based adventure game."""

# TODO: Add the full-name comment required by Project Two directions.
### Davya Paolucci text-based adventure game. ###

def show_instructions():
    """Display the game objective and available commands."""
    # TODO: Print instructions that match your game and commands.
    print("Welcome to Operation: Family Vacation!")
    print("Your family is getting ready to leave for vacation.")
    print("Collect all 6 travel essentials before encountering the Time Thief")
    print("Enter the Garage before collecting all of your items and you will miss your flight!")
    print("---------------------------------------------------")
    print("Move commands: go north, go south, go east, go west")
    print("Collect items: get item Passports, Phone Chargers, Bathing Suits, Toothbrushes, Allergy Meds, Luggage")
    print("---------------------------------------------------")

def show_status(current_room, inventory, rooms):
    """Display the player's current room, invenory and available item."""
    print("\nYou are currently in", current_room)
    print("So far, you have collected", inventory)
    print("Items collected:", len(inventory), "of 6")

    # Display an item if one is available in the current room.
    if "item" in rooms[current_room]:
        print("You see:", rooms[current_room]["item"])
	else:
		print("There are no items in this room."
			
    print("--------------------------------------------------")

def main():
    """Control the overall gameplay."""

    # Dictionary linking rooms, directions and available items.
    rooms = {
        "Living Room": {
            "north": "Office",
            "south": "Garage",
            "east": "Bathroom",
            "west": "Kitchen"
        },
        "Office": {
            "south": "Living Room",
            "east": "Master Bedroom",
            "west": "Laundry Room",
            "item": "Passports"
        },
        "Kitchen": {
            "north": "Laundry Room",
            "south": "Pantry",
            "east": "Living Room",
            "item": "Phone Chargers"
        },
        "Laundry Room": {
            "south": "Kitchen",
            "east": "Office",
            "item": "Bathing Suits"
        }
        "Bathroom": {
            "north": "Master Bedroom",
            "west": "Living Room",
            "item": "Toothbrushes"
        },
        "Pantry": {
            "north": "Kitchen",
            "east": "Garage",
            "item": "Allergy Meds"
        },
        "Master Bedroom": {
            "south": "Bathroom",
            "west": "Office",
            "item": "Luggage"
        },
        "Garage": {
            "north": "Living Room"
        }
}

### Set starting room and empty room inventory. ###
current_room = "Living Room"
inventory = []
required_items = 6
valid_directions = ["north", "south", "east", "west"]

### Display game instructions. ###
show_instructions()

### Continue gameplay loop until player enters the garage. ###
while current_room != "Garage":
    
    ### Display the players current status. ###
    show_status(current_room, inventory, rooms)

    ### Accept the players command. ###
    command = input("Enter the direction you want to move or the item you want to collect: ").strip().lower()

    ### Handle commands to move between rooms. ###
    if command.startswith("go "):
        direction = command[3:]

        ### Validate the direction entered. ###
        if direction in valid_directions and direction in rooms[current_room]:
			current_room = rooms
			[current_room][direction]
			print("You have entered", current_room)
		else:
            print("You cannot move in that direction.")
			print("You are still in", current_room)

        ### Check whether movement is available.
        elif direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
            print("You have entered the", current_room)
        
        else:
            print("You cannot move in that direction.")

    ### Handle commands to collect items. ###
    elif command.startswith("get "):
        item = command[4:]

        ### Check whether item has already been collected. ###
        if item.title() in inventory:
            print("You have already collected this item.")
			print("So far, you have collected", inventory)

        elif "item" in rooms[current_room]: 
            room_item = rooms[current_room]["item"]

            ### Validate the required item. ###
            if item == room_item.lower():
                inventory.append(room_item)

                ### Remove the item to prevent duplicate collection. ###
                del rooms[current_room]["item"]

				print("You have collected", room_item)
                print("So far, you have collected", inventory)

                ### Notify player when all items have been collected. ###
                if len(inventory) == required_items:
                    print("You have collected all 6 travel essentials!")
                    print("Head to the Garage to defeat the Time Thief!")

            else:
                print("That item is not available in this room.")
				print("So far, you have collected", inventory)
        else:
            print("That item is not available in this room.")
			print("So far, you have collected", inventory)
    ### Handle invalid commands. ###
    else:
        print("Invalid command. Please try again.")
        print("Use 'go direction' or 'get item name'.")

    ### Determine whether the player has won or lost the game. ###
    print("\nYou have encoutered the Time Thief!")
    if len(inventory) == required items:
        print("Congratulations! Your family is ready for vacation. You won!")
    else:
		print("Oh no! You did not collect all of your vacation essentials. You lose!")
        
	print("Thanks for playing Operation: Family Vacation!")
	print("GAME OVER!")

### Start the game. ###
if __name__ == "__main__":
    main()
