import time
from typing import List
from utils.extract_data_from_file import extract_data_from_file
from utils.SolutionResults import SolutionResults


colors = {
    'r': 1,
    'o': 2,
    'y': 3,
    'g': 4,
    'b': 5,
    'v': 6
}


def calculate_distance_between_colors(first_color: str, second_color: str) -> int:
    first_value = colors[first_color]
    second_value = colors[second_color]
    if second_value > first_value:
        return second_value - first_value
    elif second_value < first_value:
        return second_value - first_value + 6
    else:
        return 6


def traverse_route(route: str) -> int:
    current_color = 'r'
    current_index = 0
    total_distance = 0
    while current_index < len(route):
        next_color = route[current_index]
        distance = calculate_distance_between_colors(current_color, next_color)
        total_distance += distance
        current_color = next_color
        current_index += 1
    return total_distance


def maximize_route(route: str) -> int:
    total_distance = 1
    color_counts: List[int] = []
    for color in colors.keys():
        color_counts.append(route.count(color))
    color_counts = [color_counts[0], color_counts[5], color_counts[4],
                    color_counts[3], color_counts[2], color_counts[1]]
    while color_counts and color_counts[-1] == 0:
        color_counts.pop()
    for count in color_counts:
        if count > 0:
            total_distance += count * 6
        total_distance -= 1
    return total_distance


def solve_problem(is_official: bool) -> SolutionResults:
    start_time = time.time()
    data = extract_data_from_file(2, is_official)
    part_1 = traverse_route(data)
    part_2 = maximize_route(data)
    end_time = time.time()
    execution_time = end_time - start_time
    results = SolutionResults(1, part_1, part_2, execution_time)
    return results
