"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}

# Set the player's starting room for the simplified prototype.
current_room = "Great Hall"

# Create the gameplay loop required by the milestone.
while current_room != "exit":
    
# Within the loop, complete the required behavior in small steps:
#   1. Display the current room.
    print("You are currently in the", current_room)
#   2. Prompt for a movement command or "exit".
    command = input("Enter go north, go south, go east, go west, or exit: ").strip().lower()
#    Check for valid move, or exit    
    # Update room only after a valid movement command.
    # Continue until the required exit condition is reached.
    if command == "exit":
        current_room = "exit"
    elif command.startswith("go "):
        direction = command[3:]
#   3. Branch for a valid move, exit, or invalid input.
        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
        else:
            print("You can't move in that directon.")
    else:
        print("Invalid command. Enter a valid command.")

# TODO: Run and debug all milestone cases in prototype/README.md.
