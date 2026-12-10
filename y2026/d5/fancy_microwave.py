from itertools import product

from y2026.helpers.file_helper import append_puzzle_answer_to_yaml

puzzle_input = "[oct] [0->7] [1->9] [bksp] [*9] [/2] [4] [9] [*8]"
# puzzle_input = "[9] [*9] [/2] [1->9] [oct] [bksp]"


puzzle_input = puzzle_input.replace("[","")
puzzle_input = puzzle_input.replace("]","")
puzzle_input_as_a_list = puzzle_input.strip().split(" ")

'''

# rules

standard number: append
* : multiply the existing value by x
/ : divide the existing value by x (rounded down)
-> : change the number
oct: replace existing value with octal representation
bksp: remove the far right 

'''

workings = {}

possible_combos = [
    combo
    for length in range(1, 4)
    for combo in product(puzzle_input_as_a_list, repeat=length)
]

workings["total_combinations"] = len(possible_combos)
workings["combos"] = {}
def get_updated_value(current_display: str, button: str) -> str:

        if "oct" == button:
            octal_string = oct(int(current_display))
            return octal_string[2:]

        if "bksp" == button:
            if len(current_display) == 1:
                return "0"
            return current_display[:-1]

        if "->" in button:
            find = button[0]
            replace = button[-1]
            return current_display.replace(find, replace)

        display_value_as_int = int(current_display)

        if "*" in button:
            multiplier = int(button.strip("*"))
            new_value = display_value_as_int * multiplier
            return str(new_value)

        if "/" in button:
            divider = int(button.strip("/"))
            new_value = display_value_as_int // divider
            return str(new_value)

        button_value = int(button)
        if display_value_as_int == 0:
            return str(button_value)

        return current_display + button

for combination in possible_combos:
    display_value = "0"
    combo_as_string = ";".join(combination)
    workings["combos"][combo_as_string] = {}
    for i, button_press in enumerate(combination):
        this_button_press = f"button_press_{i}"
        workings["combos"][combo_as_string][this_button_press] = {"button_press": button_press,"current_display": display_value}
        display_value = get_updated_value(display_value, button_press)
        workings["combos"][combo_as_string][this_button_press]["updated_display"] = display_value

    workings["combos"][combo_as_string]["final_number"] = display_value

combo_total_table = []

for key, combo in workings["combos"].items():
    if combo["final_number"]:
        combo_total_table.append({int(combo["final_number"]): key})
    else:
        combo_total_table.append({f"combo_key_{key}": key})

unique_totals = {}

for entry in sorted(combo_total_table, key=lambda item: int(next(iter(item)))):
    unique_totals.update(entry)

workings["combo_totals_table"] = unique_totals

final_answer = sum(unique_totals.keys())

append_puzzle_answer_to_yaml(5,1,"Fewest instructions for single barcode", final_answer, workings)

# part 2

numbers_we_have_seen_on_the_screen = {0} # set()
numbers_we_havent_tried_the_buttons_with_yet = [0] # list[]
workings = {"all_values_found": {},
            "values_ignored_>4": [],
            "values_ignored_duplicate": [],
            "values_kept": []
            }
counter = 1
while len(numbers_we_havent_tried_the_buttons_with_yet) > 0:

    number_to_try = str(numbers_we_havent_tried_the_buttons_with_yet.pop())
    workings["all_values_found"][f"{counter}_{number_to_try}"] = []
    for button in puzzle_input_as_a_list:
        value = get_updated_value(number_to_try, button)

        if len(value) > 4:
            workings["values_ignored_>4"].append(value)
            continue
        value_as_int = int(value)
        if value_as_int not in numbers_we_have_seen_on_the_screen:
            workings["values_kept"].append(value_as_int)
            numbers_we_have_seen_on_the_screen.add(value_as_int)
            numbers_we_havent_tried_the_buttons_with_yet.append(value_as_int)
        else:
            workings["values_ignored_duplicate"].append(value)
    counter += 1

workings["numbers_we_have_seen_on_the_screen"] =  sorted(list(numbers_we_have_seen_on_the_screen))
final_answer = sum(workings["numbers_we_have_seen_on_the_screen"])
append_puzzle_answer_to_yaml(5,2,"Spam the microwave", final_answer, workings )