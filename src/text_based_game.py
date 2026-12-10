        show_status(current_room, inventory, rooms)
        command = " ".join(input("Enter go <direction> or get <item name>: ").lower().split())
        action, _, target = command.partition(" ")
        room = rooms[current_room]

        if action == "go":
            if target not in directions:
                print("Invalid direction. Choose north, south, east, or west.")
            elif target not in room:
                print("You cannot go that way. Try another direction.")
            else:
                current_room = room[target]
        elif action == "get":
            item = room.get("item")
            if not target:
                print("Enter the name of the item you want to collect.")
            elif item is None:
                print("There is no item to collect in this room.")
            elif target == item.lower():
                inventory.append(room.pop("item"))
                print(f"You collected the {item}.")
            else:
                print("That item is not available in this room.")
        else:
            print("Invalid command. Enter go <direction> or get <item name>.")

    # Entering the Control Room immediately decides the outcome.
    show_status(current_room, inventory, rooms)
    if len(inventory) == required_item_count:
        print("You defeated the Phantom Hacker and restored the systems. You win!")
    else:
        print("The Phantom Hacker caught you before you collected all six items. Game over.")

    print("Thanks for playing Cyber Lockdown!")


if __name__ == "__main__":
    main()
