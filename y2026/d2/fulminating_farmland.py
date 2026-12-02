from collections import Counter
from gettext import find

import numpy as np

from y2026.helpers.file_helper import append_puzzle_answer_to_yaml

LONG_AND_WINDING_ROAD = "".join(np.repeat("oygbvr", 3000))
PROGRAM = "yrrvrrrrggrrvogvryryvrgryvyoroyrvrygrrooyggvgrgygooyrrgryoryovryryrrrrrggoryoryryrrvvrrogrryrrvrrrrogvgogrgrggyyyoryrrrvroyoyogvrrrrovgogyyrryorovovyrvovroryroyryryvrrvrrryvoyrgyyyrorgyvrogrvrgrvyvyvryrgyvrrygyryvgvvryyvyyvgrgogoryryrvgrogryrogorgrrrrrgoyvryvrororgvrooryrgyyvvooyyvorvrroovoggyyyvrvvyvyrrgrrgrvrvvyyyryygygrrgvrorryvrryyyrrooovgvggroryorgrrogryrvryoggvorgvyyryyygoorvooryorgryrryvrogyorrryvgvrvvyyryyygvyvoorrgvrgyyryryyrvorovryryvrrvryrryrggryvryorvrvoyogggovyvyrrryrggyyryygvvyoyorgyvrvvyrggygrrvygrggryyoyygvoyyorryrrggovoryorvgyggyyvororgoyrgyrgovoryvrorrryoygryggorvrroygyorrvrvyrgyyryygggyyryovrgryryrgorygrrygyvvogyvrgvyrgrvyyogrggrovrovrrryrvrgyrrrgrgrvryorgyyrvyyyorvogrryvvryyovogvogggogyoyryryvrgryygrrovvyrogoggrovovryvvyrygvgoogggyovyvrryogrrovroyrgyggggyryyryygvyroyrrrggryvgvyyggyvrrovyvvgyrgrvgrogvryyvvryyoryggvyroggygrgvygorvgryrrgrgrorrvoovyyoyvrrvyyoryrogroggoyyorryroyor"


total_travelled = 0
substr_start = 0
workings = []

for way_point in PROGRAM:
    travelled_this_time = LONG_AND_WINDING_ROAD.find(way_point)
    total_travelled += travelled_this_time + 1

    workings.append({
        "starting-point": f"{LONG_AND_WINDING_ROAD[0:4]}....",
        "waypoint-to-find": way_point,
        "steps-to-waypoint": travelled_this_time
    })

    LONG_AND_WINDING_ROAD = LONG_AND_WINDING_ROAD[travelled_this_time + 1:]

append_puzzle_answer_to_yaml(2,1,"How far has the robot travelled",total_travelled,workings)

print("Final tally",total_travelled)

workings = {}
total_per_instruction = dict(Counter(list(PROGRAM)))

workings["totals_for_each_instruction"] = dict(total_per_instruction)
starting_instruction = "r"
original_waypoint_pattern = "roygbv"
distance_checker = original_waypoint_pattern + original_waypoint_pattern
total = 0
count = 1
while len(total_per_instruction) > 0:

    if starting_instruction not in total_per_instruction:
        continue

    yaml_el = f"loop_{count}"
    workings[yaml_el] = {}
    workings[yaml_el]["starting_instruction"] = starting_instruction
    workings[yaml_el][f"total_for_{starting_instruction}"] = total_per_instruction[starting_instruction]
    if total_per_instruction[starting_instruction] > 0:
        workings[yaml_el]["going_to_instruction"] = starting_instruction
        workings[yaml_el]["distance_to_next_waypoint"] = 6
        total += 6
        total_per_instruction[starting_instruction] -= 1
        # break
        count += 1
        continue

    if total_per_instruction[starting_instruction] == 0:


        furthest_next_character = max(
            (
                {
                    "next_instruction": char,
                    "distance":
                        distance_checker.index(char, distance_checker.index(starting_instruction)) - distance_checker.index(starting_instruction)
                }
                for char in original_waypoint_pattern
                if char in total_per_instruction
            ),
            key=lambda x: x["distance"]
        )
        del total_per_instruction[starting_instruction]

        total += furthest_next_character["distance"]
        starting_instruction = furthest_next_character["next_instruction"]
        workings[yaml_el]["distance_to_next_waypoint"] = furthest_next_character["distance"]
        workings[yaml_el]["setting_new_instruction_to"] = furthest_next_character["next_instruction"]
        if starting_instruction in total_per_instruction:
            total_per_instruction[starting_instruction] -= 1

        count += 1

append_puzzle_answer_to_yaml(2, 2, "Optimise the robot instructions", total, workings)
