from y2026.helpers.file_helper import append_puzzle_answer_to_yaml

with open("y2026/d3/map.txt", "r") as file:
    map_grid = [line.strip() for line in file]



def count_squares(grid):
    height = len(grid)
    width = len(grid[0])

    count = 0

    for y in range(height):
        for x in range(width):

            # Only consider positions containing trees
            if grid[y][x] != "#":
                continue

            # Look for another tree to the right
            for x2 in range(x + 1, width):

                if grid[y][x2] != "#":
                    continue

                # Calculate the width of the potential square
                size = x2 - x

                # Calculate the bottom row
                bottom_y = y + size

                # Make sure it fits within the grid
                if bottom_y >= height:
                    continue

                # Check whether both bottom corners contain trees
                if (
                    grid[bottom_y][x] == "#"
                    and grid[bottom_y][x2] == "#"
                ):
                    count += 1

    return count

def count_square_rotations(grid):
    height = len(grid)
    width = len(grid[0])

    # Get the coordinates of every tree
    trees = {
        (x, y)
        for y in range(height)
        for x in range(width)
        if grid[y][x] == "#"
    }

    count = 0

    # Consider every pair of trees
    for x1, y1 in trees:
        for x2, y2 in trees:

            if (x1, y1) == (x2, y2):
                continue

            # Movement between the two trees
            dx = x2 - x1
            dy = y2 - y1

            # Rotate the movement 90 degrees
            rx = -dy
            ry = dx

            # Calculate the remaining two corners
            corner3 = (x2 + rx, y2 + ry)
            corner4 = (x1 + rx, y1 + ry)

            # Check whether both corners contain trees
            if corner3 in trees and corner4 in trees:
                count += 1

    # Each square is discovered four times
    return count // 4


append_puzzle_answer_to_yaml(3,1,"How many squares does the map contain?",count_squares(map_grid),
                             {"truth": "For this one I struggled so had to ask co-pilot to walk me through it."} )

append_puzzle_answer_to_yaml(3,2,"How many squares at any rotation does the map contain?",count_square_rotations(map_grid),
                             {"truth": "For this one I struggled so had to ask co-pilot to walk me through it."} )


