def sol(input_file):
    count = 0
    value = 50

    for line in input_file:
        amount = int(line[1:])
        if line[0] == 'L':
            amount *= -1
        
        value = (value + amount) % 100

        if value == 0:
            count += 1

    return count

if __name__ == "__main__":
    input = open("input.txt")
    print(sol(input))


