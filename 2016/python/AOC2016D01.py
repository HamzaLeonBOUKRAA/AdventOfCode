from aocd import get_data
import os

puzzule_date = __file__.split('\\')[-1].split('.')[0].split('D')
year = puzzule_date[0][3:]
day = puzzule_date[1]

input_directory_folder_path = '..\\input'
input_file_path = '{0}\\AOC{1}D{2}_input.txt'.format(input_directory_folder_path,year, day)

if not os.path.exists(input_directory_folder_path):
    os.makedirs(input_directory_folder_path)

if not os.path.exists(input_file_path):
    data = get_data(year=int(year),day=int(day))
    
    with open(input_file_path, 'w') as writer:
        writer.write(data)

# Get Puzzle Input
with open(input_file_path, 'r') as reader:
    puzzle_input =  [puzzle_line for puzzle_line in reader.read().split('\n')]

instructions = [instruction.strip() for instruction in puzzle_input[0].split(',')]

def part_1():
    coordinates = [0,0]
    direction = 0
    for instruction in instructions:
        turn = instruction[0]
        distance = int(instruction[1:])
        if turn == 'R':
            direction += 1
        elif turn == 'L':
            direction -= 1
        direction %= 4
        if direction == 0:
            coordinates[1] += distance
        elif direction == 1:
            coordinates[0] += distance
        elif direction == 2:
            coordinates[1] -= distance
        elif direction == 3:
            coordinates[0] -= distance
    return coordinates[0] + coordinates[1]

def part_2():
    coordinates = [0,0]
    direction = 0
    places_visited = set()
    places_visited.add(tuple(coordinates))
    for instruction in instructions:
        turn = instruction[0]
        distance = int(instruction[1:])
        if turn == 'R':
            direction += 1
        elif turn == 'L':
            direction -= 1
        direction %= 4
        
        for _ in range(distance):
            if direction == 0:
                coordinates[1] += 1
            elif direction == 1:
                coordinates[0] += 1
            elif direction == 2:
                coordinates[1] -= 1
            elif direction == 3:
                coordinates[0] -= 1
            if tuple(coordinates) in places_visited:
                return coordinates[0] + coordinates[1]
            places_visited.add(tuple(coordinates))
       
    return [-1, -1]

if __name__ == '__main__':
    print('{0}{1} - Part 1 answer : {2}'.format(year, day, part_1()))
    print('{0}{1} - Part 2 answer : {2}'.format(year, day, part_2()))
