
# Malik Buckle
# IT 140 - Module Six Milestone
# Simplified Dragon Text Game

# Dictionary linking each room to its available directions.
rooms = {
    'Great Hall': {'south': 'Bedroom'},
    'Bedroom': {'north': 'Great Hall', 'east': 'Cellar'},
    'Cellar': {'west': 'Bedroom'}
}

# Set the player's starting room.
current_room = 'Great Hall'

print('Welcome to the Simplified Dragon Text Game!')
print('Move commands: go north, go south, go east, go west')
print('Enter exit to end the game.')

# Continue playing until the player enters exit.
while current_room != 'exit':
    print('\nYou are in the', current_room)

    # Get and normalize the player's command.
    command = input('Enter your command: ').strip().lower()

    if command == 'exit':
        current_room = 'exit'

    elif command.startswith('go '):
        direction = command[3:].strip()

        # Check whether the direction is available.
        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
        else:
            print('You cannot go that way!')

    else:
        print('Invalid command. Please enter a valid move or exit.')

print('Thank you for playing!')
