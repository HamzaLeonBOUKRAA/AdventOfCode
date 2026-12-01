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

def part_1():
    twice_counter = 0
    thrice_counter = 0

    for puzzle_line in puzzle_input:
        letter_counts = {}
        for letter in puzzle_line:
            letter_counts[letter] = letter_counts.get(letter, 0) + 1

        if 2 in letter_counts.values():
            twice_counter += 1
        if 3 in letter_counts.values():
            thrice_counter += 1

    return twice_counter * thrice_counter

def part_2():
    for first_index, first_line in enumerate(puzzle_input):
        for second_line in puzzle_input[first_index + 1:]:
            differing_letters = [
                index for index, (first_letter, second_letter)
                in enumerate(zip(first_line, second_line))
                if first_letter != second_letter
            ]

            if len(differing_letters) == 1:
                differing_index = differing_letters[0]
                return first_line[:differing_index] + first_line[differing_index + 1:]

if __name__ == '__main__':
    print('{0}{1} - Part 1 answer : {2}'.format(year, day, part_1()))
    print('{0}{1} - Part 2 answer : {2}'.format(year, day, part_2()))
