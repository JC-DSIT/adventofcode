import numpy as np

from y2026.helpers.file_helper import append_puzzle_answer_to_yaml

LONG_AND_WINDING_ROAD = "".join(np.repeat("oygbvr", 3000))
PROGRAM = "yrrvrrrrggrrvogvryryvrgryvyoroyrvrygrrooyggvgrgygooyrrgryoryovryryrrrrrggoryoryryrrvvrrogrryrrvrrrrogvgogrgrggyyyoryrrrvroyoyogvrrrrovgogyyrryorovovyrvovroryroyryryvrrvrrryvoyrgyyyrorgyvrogrvrgrvyvyvryrgyvrrygyryvgvvryyvyyvgrgogoryryrvgrogryrogorgrrrrrgoyvryvrororgvrooryrgyyvvooyyvorvrroovoggyyyvrvvyvyrrgrrgrvrvvyyyryygygrrgvrorryvrryyyrrooovgvggroryorgrrogryrvryoggvorgvyyryyygoorvooryorgryrryvrogyorrryvgvrvvyyryyygvyvoorrgvrgyyryryyrvorovryryvrrvryrryrggryvryorvrvoyogggovyvyrrryrggyyryygvvyoyorgyvrvvyrggygrrvygrggryyoyygvoyyorryrrggovoryorvgyggyyvororgoyrgyrgovoryvrorrryoygryggorvrroygyorrvrvyrgyyryygggyyryovrgryryrgorygrrygyvvogyvrgvyrgrvyyogrggrovrovrrryrvrgyrrrgrgrvryorgyyrvyyyorvogrryvvryyovogvogggogyoyryryvrgryygrrovvyrogoggrovovryvvyrygvgoogggyovyvrryogrrovroyrgyggggyryyryygvyroyrrrggryvgvyyggyvrrovyvvgyrgrvgrogvryyvvryyoryggvyroggygrgvygorvgryrrgrgrorrvoovyyoyvrrvyyoryrogroggoyyorryroyorJ"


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

