import time
from typing import List
from utils.extract_data_from_file import extract_data_from_file
from utils.get_list_of_lines import get_list_of_lines
from utils.SolutionResults import SolutionResults


def create_frequency_dictionary(lines: List[str]) -> dict[str, int]:
    frequencies: dict[str, int] = {}
    for line in lines:
        if line in frequencies:
            frequencies[line] += 1
        else:
            frequencies[line] = 1
    return frequencies


def determine_most_popular_keys(values: dict[str, int]) -> List[str]:
    result: List[str] = sorted(
        values, key=lambda k: values[k], reverse=True)[:3]
    return result


def determine_least_popular_keys(values: dict[str, int]) -> List[str]:
    result: List[str] = sorted(
        values, key=lambda k: values[k], reverse=False)[:3]
    return result


def multiply_keys(keys: List[str]) -> int:
    result = 1
    for key in keys:
        result *= int(key)
    return result


def solve_problem(is_official: bool) -> SolutionResults:
    start_time = time.time()
    data = extract_data_from_file(1, is_official)
    rows = get_list_of_lines(data)
    frequencies = create_frequency_dictionary(rows)
    popular_keys = determine_most_popular_keys(frequencies)
    unpopular_keys = determine_least_popular_keys(frequencies)
    part_1 = multiply_keys(popular_keys)
    part_2 = multiply_keys(unpopular_keys)
    end_time = time.time()
    execution_time = end_time - start_time
    results = SolutionResults(1, part_1, part_2, execution_time)
    return results
