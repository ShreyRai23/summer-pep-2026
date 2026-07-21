print("Give 2 numbers to divide")
print("Type q to quit")

while True: 
    first = input("First number: ")
    if first == 'q':
        break
    second = input("Second number: ")
    if second == 'q':
        break
    try:
        result = float(first) / float(second)
        print("Result: ", result)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except ValueError:
        print("Error: Please enter valid numbers.")