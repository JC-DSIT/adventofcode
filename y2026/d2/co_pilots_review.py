from collections import Counter

from y2026.helpers.file_helper import append_puzzle_answer_to_yaml


ROAD_PATTERN = "oygbvr"
OPTIMISATION_PATTERN = "roygbv"
STARTING_INSTRUCTION = "r"

PROGRAM = (
    # Keep your existing PROGRAM string here unchanged.
    "yrrvrrrrggrrvogvryryvrgryvyoroyrvrygrrooyggvgrgygooyrrgryoryovryry"
    "rrrrrggoryoryryrrvvrrogrryrrvrrrrogvgogrgrggyyyoryrrrvroyoyogvrrrro"
    "vgogyyrryorovovyrvovroryroyryryvrrvrrryvoyrgyyyrorgyvrogrvrgrvyvyvr"
    "yrgyvrrygyryvgvvryyvyyvgrgogoryryrvgrogryrogorgrrrrrgoyvryvrororgvro"
    "oryrgyyvvooyyvorvrroovoggyyyvrvvyvyrrgrrgrvrvvyyyryygygrrgvrorryvrr"
    "yyyrrooovgvggroryorgrrogryrvryoggvorgvyyryyygoorvooryorgryrryvrogyor"
    "rryvgvrvvyyryyygvyvoorrgvrgyyryryyrvorovryryvrrvryrryrggryvryorvrvoy"
    "ogggovyvyrrryrggyyryygvvyoyorgyvrvvyrggygrrvygrggryyoyygvoyyorryrrgg"
    "ovoryorvgyggyyvororgoyrgyrgovoryvrorrryoygryggorvrroygyorrvrvyrgyyryy"
    "gggyyryovrgryryrgorygrrygyvvogyvrgvyrgrvyyogrggrovrovrrryrvrgyrrrgrg"
    "rvryorgyyrvyyyorvogrryvvryyovogvogggogyoyryryvrgryygrrovvyrogoggrovov"
    "ryvvyrygvgoogggyovyvrryogrrovroyrgyggggyryyryygvyroyrrrggryvgvyyggyvr"
    "rovyvvgyrgrvgrogvryyvvryyoryggvyroggygrgvygorvgryrrgrgrorrvoovyyoyvrr"
    "vyyoryrogroggoyyorryroyor"
)


def make_position_lookup(pattern: str) -> dict[str, int]:
    """Return each instruction's position in a circular pattern."""
    return {
        instruction: position
        for position, instruction in enumerate(pattern)
    }


def make_distance_lookup(pattern: str) -> dict[str, dict[str, int]]:
    """Precalculate every possible clockwise distance."""
    positions = make_position_lookup(pattern)
    pattern_length = len(pattern)

    return {
        start: {
            destination: (
                positions[destination] - positions[start]
            ) % pattern_length
            for destination in pattern
        }
        for start in pattern
    }


def calculate_part_one(
    program: str,
    road_pattern: str,
) -> tuple[int, list[dict]]:
    """
    Calculate the distance without constructing or searching the full road.

    current_position represents the next road character the robot will inspect.
    """
    positions = make_position_lookup(road_pattern)
    pattern_length = len(road_pattern)

    current_position = 0
    total_travelled = 0
    workings = []

    for waypoint in program:
        if waypoint not in positions:
            raise ValueError(f"Unknown waypoint: {waypoint!r}")

        distance = (
            positions[waypoint] - current_position
        ) % pattern_length + 1

        workings.append(
            {
                "starting-point": "".join(
                    road_pattern[
                        (current_position + offset) % pattern_length
                    ]
                    for offset in range(4)
                )
                + "....",
                "waypoint-to-find": waypoint,
                "steps-to-waypoint": distance,
            }
        )

        total_travelled += distance
        current_position = (
            current_position + distance
        ) % pattern_length

    return total_travelled, workings


def calculate_part_two(
    program: str,
    pattern: str,
    starting_instruction: str,
) -> tuple[int, dict]:
    """
    Process repeated instructions in batches.

    Jumping to a new instruction completes one occurrence. Any remaining
    occurrences of that instruction require one complete circuit each.
    """
    invalid_instructions = set(program) - set(pattern)

    if invalid_instructions:
        raise ValueError(
            "PROGRAM contains instructions missing from the pattern: "
            f"{sorted(invalid_instructions)}"
        )

    if starting_instruction not in pattern:
        raise ValueError(
            f"Starting instruction {starting_instruction!r} "
            "is missing from the pattern"
        )

    instruction_counts = Counter(program)
    distances = make_distance_lookup(pattern)
    circuit_length = len(pattern)

    workings = {
        "totals_for_each_instruction": dict(instruction_counts)
    }

    current_instruction = starting_instruction
    total_distance = 0
    operation_number = 1

    while instruction_counts:
        operation_key = f"operation_{operation_number}"

        # Process every remaining occurrence of the current instruction.
        # Each occurrence requires one complete circuit.
        repeat_count = instruction_counts.pop(
            current_instruction,
            0,
        )

        if repeat_count:
            repeat_distance = repeat_count * circuit_length
            total_distance += repeat_distance

            workings[operation_key] = {
                "operation": "repeat-current-instruction",
                "instruction": current_instruction,
                "instruction-count": repeat_count,
                "distance-per-instruction": circuit_length,
                "distance-travelled": repeat_distance,
                "total-distance": total_distance,
            }

            operation_number += 1

        if not instruction_counts:
            break

        # Choose the furthest remaining instruction.
        next_instruction = max(
            instruction_counts,
            key=distances[current_instruction].get,
        )

        jump_distance = distances[current_instruction][next_instruction]
        total_distance += jump_distance

        # Arriving at the next instruction fulfils one occurrence.
        instruction_counts[next_instruction] -= 1

        workings[f"operation_{operation_number}"] = {
            "operation": "move-to-next-instruction",
            "starting-instruction": current_instruction,
            "destination-instruction": next_instruction,
            "distance-travelled": jump_distance,
            "remaining-destination-instructions": (
                instruction_counts[next_instruction]
            ),
            "total-distance": total_distance,
        }

        if instruction_counts[next_instruction] == 0:
            del instruction_counts[next_instruction]

        current_instruction = next_instruction
        operation_number += 1

    return total_distance, workings


def main() -> None:
    part_one_total, part_one_workings = calculate_part_one(
        PROGRAM,
        ROAD_PATTERN,
    )

    append_puzzle_answer_to_yaml(
        2,
        1,
        "How far has the robot travelled",
        part_one_total,
        part_one_workings,
    )

    print("Part 1 final tally:", part_one_total)

    part_two_total, part_two_workings = calculate_part_two(
        PROGRAM,
        OPTIMISATION_PATTERN,
        STARTING_INSTRUCTION,
    )

    append_puzzle_answer_to_yaml(
        2,
        2,
        "Optimise the robot instructions",
        part_two_total,
        part_two_workings,
    )

    print("Part 2 optimised tally:", part_two_total)


if __name__ == "__main__":
    main()