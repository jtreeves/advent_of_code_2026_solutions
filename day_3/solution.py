import time
from math import atan, degrees
from utils.extract_data_from_file import extract_data_from_file
from utils.get_list_of_lines import get_list_of_lines
from utils.SolutionResults import SolutionResults

Coordinate = tuple[float, float]
Square = frozenset[Coordinate]


def calculate_dimensional_differences(first_point: Coordinate, second_point: Coordinate) -> list[float]:
    x1, y1 = first_point
    x2, y2 = second_point
    x_diff = x2 - x1
    y_diff = y2 - y1
    return [x_diff, y_diff]


def calculate_distance(first_point: Coordinate, second_point: Coordinate) -> float:
    x_dist, y_dist = calculate_dimensional_differences(
        first_point, second_point)
    return (x_dist**2 + y_dist**2)**(1/2)


def calculate_slope(first_point: Coordinate, second_point: Coordinate) -> float:
    x_dist, y_dist = calculate_dimensional_differences(
        first_point, second_point)
    if x_dist != 0:
        return y_dist / x_dist
    else:
        return float('inf')


def calculate_angle(vertex: Coordinate, first_point: Coordinate, second_point: Coordinate) -> float:
    first_slope = calculate_slope(vertex, first_point)
    second_slope = calculate_slope(vertex, second_point)
    numerator = first_slope - second_slope
    denominator = 1 + first_slope * second_slope
    if (first_slope == float('inf') and second_slope == 0) or (first_slope == 0 and second_slope == float('inf')):
        return 90
    elif denominator != 0:
        ratio = numerator / denominator
        value = abs(ratio)
        radians = atan(value)
        return degrees(radians)
    else:
        return 90


def find_midpoint(first_point: Coordinate, second_point: Coordinate) -> Coordinate:
    x1, y1 = first_point
    x2, y2 = second_point
    x_sum = x1 + x2
    y_sum = y1 + y2
    return (x_sum/2, y_sum/2)


def find_core_intercept_of_line(slope: float, point: Coordinate) -> float:
    x1, y1 = point
    return y1 - slope * x1


def find_solutions_to_quadratic_equation(a: float, b: float, c: float) -> list[float]:
    radicand = b**2 - 4*a*c
    root = radicand**(1/2)
    numerator1 = -b + root
    numerator2 = -b - root
    denominator = 2*a
    return [numerator1/denominator, numerator2/denominator]


def find_center_radius_slope_intercept_from_circle_line(first_point: Coordinate, second_point: Coordinate) -> list[float]:
    center = find_midpoint(first_point, second_point)
    xc, yc = center
    radius = calculate_distance(first_point, second_point) / 2
    perpendicular_slope = calculate_slope(first_point, second_point)
    if perpendicular_slope == float('inf'):
        slope = 0
    elif perpendicular_slope != 0:
        slope = -1 / perpendicular_slope
    else:
        slope = float('inf')
    intercept = find_core_intercept_of_line(slope, center)
    return [xc, yc, radius, slope, intercept]


def find_quadratic_coefficients_from_circle_line(xc: float, yc: float, radius: float, slope: float, intercept: float) -> list[float]:
    a = 1 + slope**2
    b = 2 * (slope * intercept - slope * yc - xc)
    c = xc**2 + yc**2 + intercept**2 - radius**2 - 2*intercept*yc
    return [a, b, c]


def find_final_hypothetical_tree(crown: Coordinate, first_point: Coordinate, second_point: Coordinate) -> Coordinate:
    xc, yc, radius, slope, intercept = find_center_radius_slope_intercept_from_circle_line(
        first_point, second_point)
    if slope == float('inf'):
        return (xc, 2 * yc - crown[1])
    a, b, c = find_quadratic_coefficients_from_circle_line(
        xc, yc, radius, slope, intercept)
    x1, x2 = find_solutions_to_quadratic_equation(a, b, c)
    if x1 == x2:
        return (float('inf'), float('inf'))
    else:
        y1 = slope * x1 + intercept
        y2 = slope * x2 + intercept
        point1 = (round(x1), round(y1))
        point2 = (round(x2), round(y2))
        if point1 == crown:
            return point2
        else:
            return point1


def find_trees_in_forest(forest: list[str]) -> set[Coordinate]:
    trees: set[Coordinate] = set()
    height = len(forest)
    width = len(forest[0])
    for x in range(width):
        for y in range(height):
            if forest[y][x] == '#':
                trees.add((x, y))
    return trees


def determine_possible_squares_from_crown(crown: Coordinate, x_limit: float, y_limit: float) -> set[Square]:
    possible_squares: set[Square] = set()
    crown_x, crown_y = crown
    x_space = x_limit - crown_x + 1
    y_space = y_limit - crown_y + 1
    max_distance = max(x_space, y_space)
    increment = 1
    while increment < max_distance:
        possible_squares.add(frozenset((
            (crown_x, crown_y),
            (crown_x + increment, crown_y + increment),
            (crown_x, crown_y + increment),
            (crown_x + increment, crown_y)
        )))
        increment += 1
    return possible_squares


def find_all_rotational_squares_from_crown(crown: Coordinate, trees: set[Coordinate]) -> set[Square]:
    squares: set[Square] = set()
    distances: dict[Coordinate, float] = {}
    for tree in trees:
        if tree != crown:
            distance = calculate_distance(crown, tree)
            distances[tree] = distance
    for main_coordinate, main_distance in distances.items():
        for compare_coordinate, compare_distance in distances.items():
            if main_distance == compare_distance and main_coordinate != compare_coordinate:
                angle = calculate_angle(
                    crown, main_coordinate, compare_coordinate)
                if angle == 90:
                    final_tree = find_final_hypothetical_tree(
                        crown, main_coordinate, compare_coordinate)
                    if final_tree in trees:
                        squares.add(frozenset((crown, main_coordinate,
                                    compare_coordinate, final_tree)))
    return squares


def count_squares_in_trees(trees: set[Coordinate]) -> int:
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


def count_rotational_squares_in_trees(trees: set[Coordinate]) -> int:
    all_squares: set[Square] = set()
    for tree in trees:
        squares = find_all_rotational_squares_from_crown(tree, trees)
        all_squares.update(squares)
    return len(all_squares)


def solve_problem(is_official: bool) -> SolutionResults:
    start_time = time.time()
    data = extract_data_from_file(3, is_official)
    rows = get_list_of_lines(data)
    trees = find_trees_in_forest(rows)
    part_1 = count_squares_in_trees(trees)
    part_2 = count_rotational_squares_in_trees(trees)
    end_time = time.time()
    execution_time = end_time - start_time
    results = SolutionResults(1, part_1, part_2, execution_time)
    return results
