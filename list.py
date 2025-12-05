if __name__ == '__main__':
    # Read the number of commands
    N = int(input())

    # Initialize the empty list
    my_list = []

    # Iterate through each command
    for _ in range(N):
        # Read the line and split it by spaces
        # Example: "insert 0 5" becomes ['insert', '0', '5']
        command_input = input().split()

        # The first word is the command type
        cmd = command_input[0]

        # Check the command type and perform the operation
        if cmd == "insert":
            # insert takes index and element: insert(i, e)
            index = int(command_input[1])
            element = int(command_input[2])
            my_list.insert(index, element)

        elif cmd == "print":
            print(my_list)

        elif cmd == "remove":
            # remove takes the element to remove
            element = int(command_input[1])
            my_list.remove(element)

        elif cmd == "append":
            # append takes the element to add
            element = int(command_input[1])
            my_list.append(element)

        elif cmd == "sort":
            my_list.sort()

        elif cmd == "pop":
            my_list.pop()

        elif cmd == "reverse":
            my_list.reverse()
