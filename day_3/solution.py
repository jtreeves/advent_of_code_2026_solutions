import time
from typing import List, Set
from utils.extract_data_from_file import extract_data_from_file
from utils.get_list_of_lines import get_list_of_lines
from utils.SolutionResults import SolutionResults

Coordinate = tuple[int, int]
Square = tuple[Coordinate, Coordinate, Coordinate, Coordinate]


def find_trees_in_forest(forest: List[str]) -> Set[Coordinate]:
    trees: Set[Coordinate] = set()
    height = len(forest)
    width = len(forest[0])
    for x in range(width):
        for y in range(height):
            if forest[y][x] == '#':
                trees.add((x, y))
    return trees


def determine_possible_squares_from_crown(crown: Coordinate, x_limit: int, y_limit: int) -> Set[Square]:
    possible_squares: Set[Square] = set()
    crown_x, crown_y = crown
    x_space = x_limit - crown_x + 1
    y_space = y_limit - crown_y + 1
    max_distance = max(x_space, y_space)
    increment = 1
    while increment < max_distance:
        possible_squares.add((
            (crown_x, crown_y),
            (crown_x + increment, crown_y + increment),
            (crown_x, crown_y + increment),
            (crown_x + increment, crown_y)
        ))
        increment += 1
    return possible_squares


def count_squares_in_trees(trees: Set[Coordinate]) -> int:
    squares = 0
    max_x = max(x for x, _y in trees)
    max_y = max(y for _x, y in trees)
    for tree in trees:
        possible_squares = determine_possible_squares_from_crown(
            tree, max_x, max_y)
        for square in possible_squares:
            if trees.issuperset(square):
                squares += 1
    return squares


def solve_problem(is_official: bool) -> SolutionResults:
    start_time = time.time()
    data = extract_data_from_file(3, is_official)
    rows = get_list_of_lines(data)
    trees = find_trees_in_forest(rows)
    squares = count_squares_in_trees(trees)
    part_1 = squares
    part_2 = 2
    end_time = time.time()
    execution_time = end_time - start_time
    results = SolutionResults(1, part_1, part_2, execution_time)
    return results
