from aocd import get_data
import os
from collections import Counter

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

numbers = [int(line) for line in puzzle_input if line.strip().lstrip('-').isdigit()]


def part_1():
    most_common = Counter(numbers).most_common(3)
    product = most_common[0][0] * most_common[1][0] * most_common[2][0]
    return product

def part_2():
    least_common = sorted(Counter(numbers).items(), key=lambda item: item[1])[:3]
    product = least_common[0][0] * least_common[1][0] * least_common[2][0]
    return product

if __name__ == '__main__':
    print('{0}{1} - Part 1 answer : {2}'.format(year, day, part_1()))
    print('{0}{1} - Part 2 answer : {2}'.format(year, day, part_2()))
