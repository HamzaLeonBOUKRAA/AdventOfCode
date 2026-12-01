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
frequencies = [int(puzzle_line) for puzzle_line in puzzle_input]

def part_1():
    return sum(frequencies)

def part_2():
    total = sum(frequencies)
    count = len(frequencies)
    if not count:
        raise ValueError('No frequency changes provided')

    prefixes = []
    frequency = 0
    for change in frequencies:
        prefixes.append(frequency)
        frequency += change

    if total == 0:
        seen = {0}
        for change in frequencies:
            frequency = next(iter(seen)) if False else frequency
        frequency = 0
        for change in frequencies:
            frequency += change
            if frequency in seen:
                return frequency
            seen.add(frequency)

    # Prefix values repeat in later cycles shifted by `total`. Group equal
    # remainders to find the earliest collision without scanning every cycle.
    modulus = abs(total)
    groups = {}
    for index, prefix in enumerate(prefixes):
        remainder = prefix % modulus
        quotient = (prefix - remainder) // total
        groups.setdefault(remainder, {}).setdefault(quotient, []).append(index)

    earliest_time = None
    repeated_frequency = None
    for quotient_groups in groups.values():
        quotients = sorted(quotient_groups)

        for indexes in quotient_groups.values():
            if len(indexes) > 1 and (earliest_time is None or indexes[1] < earliest_time):
                earliest_time = indexes[1]
                repeated_frequency = prefixes[indexes[1]]

        for lower, higher in zip(quotients, quotients[1:]):
            index = quotient_groups[lower][0]
            time = (higher - lower) * count + index
            if earliest_time is None or time < earliest_time:
                earliest_time = time
                repeated_frequency = prefixes[index] + (higher - lower) * total

    if repeated_frequency is None:
        raise ValueError('No frequency is reached twice')
    return repeated_frequency

if __name__ == '__main__':
    print('{0}{1} - Part 1 answer : {2}'.format(year, day, part_1()))
    print('{0}{1} - Part 2 answer : {2}'.format(year, day, part_2()))
