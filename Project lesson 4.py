ruangan = 'library'
inventory = []
gameover = False

print('Welcome to the mini adventure game!')
print('Find the key and escape the room.')

while not gameover:

    if ruangan == 'library':
        print('\nYou are in a dusty library, there is a way to the north')
        if 'key' not in inventory:
            print('You see a shiny key on the table')

        command = input('What do you do?> ').lower()

        if command == 'go north':
            ruangan = 'hallway'
        elif command == 'get key':
            if 'key' not in inventory:
                print('You picked up the key')
                inventory.append('key')
            else:
                print('You already have the key.')

    elif ruangan == 'hallway':
        print('\nYou are in a long hallway. There is a large, locked door at the end.')
        print('The only way back is south.')

        command = input('What do you do? > ').lower()

        if command == 'go south':
            ruangan = 'library'
        elif command == "unlock door":
            if "key" in inventory:
                print("You used the key and unlocked the door. You escaped! YOU WIN!")
                gameover = True  
            else:
                print("The door is locked! You need a key.")
        else:
            print("Sorry, you can't do that.")
