command = ''

while command.lower() != 'quit':
    command = input('> ').lower()
    if command == 'start':
        print('Car started... Ready to go!')
    elif command == 'stop':
        print('Car stopped.')
    elif command == 'help':
        print("""
        start - to start the car
        stop - to stop the car 
        quit = to exit the game
            """)
    elif command == 'quit':
        print('Exiting the game...')
        break
    else:
        print('Invalid command. Type "help" for a list of commands.')

