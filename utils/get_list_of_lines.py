def get_list_of_lines(block: str) -> list[str]:
    lines = block.split("\n")
    return list(filter(None, lines))
