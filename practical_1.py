def vacuum_cleaner(rooms):

    print("Initial Room Status:\n")

    for i in range(len(rooms)):

        print(f"Vacuum enters Room {i + 1}")

        if rooms[i] == 'D':

            print("Room is Dirty")

            print(f"Cleaning Started in Room {i + 1}")

            rooms[i] = 'C'   # Mark room as clean after cleaning

            print("Cleaning Completed .....\n")

        else:

            print("Room is Already Clean ......\n")

    print("Final Room Status:")
    print(rooms)


rooms = ['C', 'C', 'D', 'D', 'C', 'D']

vacuum_cleaner(rooms)